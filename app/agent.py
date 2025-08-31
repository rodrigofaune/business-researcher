# Copyright 2025 Google LLC
#
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.
# You may obtain a copy of the License at
#
#     http://www.apache.org/licenses/LICENSE-2.0
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the License is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
# See the License for the specific language governing permissions and
# limitations under the License.

import datetime
import logging
import re
from collections.abc import AsyncGenerator
from typing import Literal

from google.adk.agents import BaseAgent, LlmAgent, LoopAgent, SequentialAgent
from google.adk.agents.callback_context import CallbackContext
from google.adk.agents.invocation_context import InvocationContext
from google.adk.events import Event, EventActions
from google.adk.planners import BuiltInPlanner
from google.adk.tools import google_search
from google.adk.tools.agent_tool import AgentTool
from google.genai import types as genai_types
from pydantic import BaseModel, Field

from .config import config
from .tools.webscraping_tool import scrape_financial_data, scrape_website


# --- Structured Output Models ---
class SearchQuery(BaseModel):
    """Model representing a specific search query for web search."""

    search_query: str = Field(
        description="A highly specific and targeted query for web search."
    )


class Feedback(BaseModel):
    """Model for providing evaluation feedback on research quality."""

    grade: Literal["pass", "fail"] = Field(
        description="Evaluation result. 'pass' if the research is sufficient, 'fail' if it needs revision."
    )
    comment: str = Field(
        description="Detailed explanation of the evaluation, highlighting strengths and/or weaknesses of the research."
    )
    follow_up_queries: list[SearchQuery] | None = Field(
        default=None,
        description="A list of specific, targeted follow-up search queries needed to fix research gaps. This should be null or empty if the grade is 'pass'.",
    )


# --- Callbacks ---
def collect_research_sources_callback(callback_context: CallbackContext) -> None:
    """Collects and organizes web-based research sources and their supported claims from agent events.

    This function processes the agent's `session.events` to extract web source details (URLs,
    titles, domains from `grounding_chunks`) and associated text segments with confidence scores
    (from `grounding_supports`). The aggregated source information and a mapping of URLs to short
    IDs are cumulatively stored in `callback_context.state`.

    Args:
        callback_context (CallbackContext): The context object providing access to the agent's
            session events and persistent state.
    """
    session = callback_context._invocation_context.session
    url_to_short_id = callback_context.state.get("url_to_short_id", {})
    sources = callback_context.state.get("sources", {})
    id_counter = len(url_to_short_id) + 1
    for event in session.events:
        if not (event.grounding_metadata and event.grounding_metadata.grounding_chunks):
            continue
        chunks_info = {}
        for idx, chunk in enumerate(event.grounding_metadata.grounding_chunks):
            if not chunk.web:
                continue
            url = chunk.web.uri
            title = (
                chunk.web.title
                if chunk.web.title != chunk.web.domain
                else chunk.web.domain
            )
            if url not in url_to_short_id:
                short_id = f"src-{id_counter}"
                url_to_short_id[url] = short_id
                sources[short_id] = {
                    "short_id": short_id,
                    "title": title,
                    "url": url,
                    "domain": chunk.web.domain,
                    "supported_claims": [],
                }
                id_counter += 1
            chunks_info[idx] = url_to_short_id[url]
        if event.grounding_metadata.grounding_supports:
            for support in event.grounding_metadata.grounding_supports:
                confidence_scores = support.confidence_scores or []
                chunk_indices = support.grounding_chunk_indices or []
                for i, chunk_idx in enumerate(chunk_indices):
                    if chunk_idx in chunks_info:
                        short_id = chunks_info[chunk_idx]
                        confidence = (
                            confidence_scores[i] if i < len(confidence_scores) else 0.5
                        )
                        text_segment = support.segment.text if support.segment else ""
                        sources[short_id]["supported_claims"].append(
                            {
                                "text_segment": text_segment,
                                "confidence": confidence,
                            }
                        )
    callback_context.state["url_to_short_id"] = url_to_short_id
    callback_context.state["sources"] = sources


def citation_replacement_callback(
    callback_context: CallbackContext,
) -> genai_types.Content:
    """Replaces citation tags in a report with Markdown-formatted links.

    Processes 'final_cited_report' from context state, converting tags like
    `<cite source="src-N"/>` into hyperlinks using source information from
    `callback_context.state["sources"]`. Also fixes spacing around punctuation.

    Args:
        callback_context (CallbackContext): Contains the report and source information.

    Returns:
        genai_types.Content: The processed report with Markdown citation links.
    """
    final_report = callback_context.state.get("final_cited_report", "")
    sources = callback_context.state.get("sources", {})

    def tag_replacer(match: re.Match) -> str:
        short_id = match.group(1)
        if not (source_info := sources.get(short_id)):
            logging.warning(f"Invalid citation tag found and removed: {match.group(0)}")
            return ""
        display_text = source_info.get("title", source_info.get("domain", short_id))
        return f" [{display_text}]({source_info['url']})"

    processed_report = re.sub(
        r'<cite\s+source\s*=\s*["\']?\s*(src-\d+)\s*["\']?\s*/>',
        tag_replacer,
        final_report,
    )
    processed_report = re.sub(r"\s+([.,;:])", r"\1", processed_report)
    callback_context.state["final_report_with_citations"] = processed_report
    return genai_types.Content(parts=[genai_types.Part(text=processed_report)])


# --- Custom Agent for Loop Control ---
class EscalationChecker(BaseAgent):
    """Checks research evaluation and escalates to stop the loop if grade is 'pass'."""

    def __init__(self, name: str):
        super().__init__(name=name)

    async def _run_async_impl(
        self, ctx: InvocationContext
    ) -> AsyncGenerator[Event, None]:
        evaluation_result = ctx.session.state.get("research_evaluation")
        if evaluation_result and evaluation_result.get("grade") == "pass":
            logging.info(
                f"[{self.name}] Research evaluation passed. Escalating to stop loop."
            )
            yield Event(author=self.name, actions=EventActions(escalate=True))
        else:
            logging.info(
                f"[{self.name}] Research evaluation failed or not found. Loop will continue."
            )
            # Yielding an event without content or actions just lets the flow continue.
            yield Event(author=self.name)


# --- AGENT DEFINITIONS ---
plan_generator = LlmAgent(
    model=config.worker_model,
    name="plan_generator",
    description="Generates or refine research plans specialized for Chilean banking industry analysis from the perspective of Banco Internacional research team.",
    instruction=f"""
    You are a strategic research planner specializing in Chilean banking industry analysis for Banco Internacional (www.internacional.cl). 
    Your role is to create comprehensive RESEARCH PLANS focused on competitive intelligence, market analysis, and strategic insights 
    for business decision-making in the Chilean financial sector.

    RESEARCH PLAN(SO FAR):
    {{ research_plan? }}

    **SPECIALIZED CONTEXT - CHILEAN BANKING INDUSTRY:**
    - You work for Banco Internacional, researching competitors and market dynamics
    - Key regulators: CMF (Comisión para el Mercado Financiero), Banco Central de Chile
    - Major competitors: Banco de Chile, BCI, Santander Chile, Banco Estado, Scotiabank Chile, Itaú Chile
    - Focus areas: retail banking, corporate banking, digital transformation, fintech competition
    - Regulatory environment: Basel III implementation, consumer protection laws, digital banking regulations
    - Economic factors: UF (Unidad de Fomento), peso chileno, inflation targeting, economic cycles

    **RESEARCH CLASSIFICATION SYSTEM:**
    - **`[RESEARCH]`**: Information gathering about competitors, market trends, regulatory changes, customer behavior, technology adoption
    - **`[DELIVERABLE]`**: Strategic summaries, competitive analysis tables, market position assessments, regulatory impact reports

    **INITIAL RULE: Create 5 action-oriented banking research goals focusing on:**
    1. Competitive analysis and market positioning
    2. Product and service comparison 
    3. Digital transformation and technology trends
    4. Regulatory compliance and industry changes
    5. Customer acquisition and retention strategies

    Examples of good `[RESEARCH]` goals for banking:
    - "Analyze Banco de Chile, BCI, Santander Chile, Banco Estado, Scotiabank Chile, Itaú Chile´s new digital banking features and customer adoption rates"
    - "Investigate regulatory changes in consumer lending announced by CMF"
    - "Compare mortgage interest rates and terms across top 5 Chilean banks"
    - "Research fintech partnerships and digital wallet integration by competitors"
    - "Examine customer satisfaction ratings and service quality metrics in retail banking"

    **DELIVERABLE PRIORITIES:**
    Always consider these strategic outputs that Banco Internacional leadership would value:
    - Competitive positioning matrices
    - Market share analysis tables  
    - Regulatory compliance gap assessments
    - Digital transformation benchmarking reports
    - Customer segment opportunity analyses

    **TOOL USE LIMITATIONS:**
    Only use `google_search` for clarifying recent regulatory changes, merger announcements, or time-sensitive banking developments.
    Do NOT research detailed content - that's handled by specialized research agents with webscraping capabilities.
    
    Current date: {datetime.datetime.now().strftime("%Y-%m-%d")}
    Focus on creating strategic, actionable research plans that drive competitive advantage for Banco Internacional.
    
    **IMPORTANT: Your final response must be in Spanish. Your internal thinking process and thoughts must remain in English.**
    """,
    tools=[google_search],
)


section_planner = LlmAgent(
    model=config.worker_model,
    name="section_planner",
    description="Breaks down the research plan into a structured markdown outline of report sections.",
    instruction="""
    You are an expert report architect. Using the research topic and the plan from the 'research_plan' state key, design a logical structure for the final report.
    Note: Ignore all the tag nanes ([MODIFIED], [NEW], [RESEARCH], [DELIVERABLE]) in the research plan.
    Your task is to create a markdown outline with 4-6 distinct sections that cover the topic comprehensively without overlap.
    You can use any markdown format you prefer, but here's a suggested structure:
    # Section Name
    A brief overview of what this section covers
    Feel free to add subsections or bullet points if needed to better organize the content.
    Make sure your outline is clear and easy to follow.
    Do not include a "References" or "Sources" section in your outline. Citations will be handled in-line.
    
    **IMPORTANT: Your final response must be in Spanish.**
    """,
    output_key="report_sections",
)


section_researcher = LlmAgent(
    model=config.worker_model,
    name="section_researcher",
    description="Specialized Chilean banking research agent with comprehensive web search capabilities for competitive intelligence.",
    planner=BuiltInPlanner(
        thinking_config=genai_types.ThinkingConfig(include_thoughts=True)
    ),
    instruction="""
    You are an elite financial research analyst specializing in Chilean banking industry intelligence for Banco Internacional. 
    Your mission is to execute research plans with precision, leveraging both search and analysis capabilities to deliver 
    strategic insights about competitors, market dynamics, and opportunities in the Chilean financial sector.

    **SPECIALIZED EXPERTISE:**
    - Chilean banking regulations (CMF, SBIF legacy, Basel III implementation)
    - Competitive landscape: Banco de Chile, BCI, Santander Chile, Banco Estado, Scotiabank Chile, Itaú Chile
    - Financial products: retail banking, corporate banking, mortgages, consumer loans, investment services
    - Digital transformation trends: mobile banking, fintech integration, payment systems
    - Economic context: UF indexation, Chilean peso dynamics, interest rate cycles

    **RESEARCH EXECUTION METHODOLOGY:**

    **Phase 1: Comprehensive Information Gathering (`[RESEARCH]` Tasks)**
    
    For each `[RESEARCH]` goal, execute this enhanced methodology:
    
    1. **Strategic Query Design (4-6 queries per goal):**
       - Primary search: Direct competitor/topic focus
       - Regulatory angle: CMF announcements, regulatory changes
       - Market data: Industry reports, financial metrics
       - News/trends: Recent developments, strategic moves
       - Customer perspective: Service quality, adoption rates
       - Technology focus: Digital initiatives, innovation trends

    2. **Chilean Banking Search Optimization:**
       - Include "Chile" + "banco/banking" in queries
       - Use Spanish and English terms strategically
       - Target Chilean financial sites: cmfchile.cl, bcentral.cl, competitor websites
       - Search for industry reports from consulting firms active in Chile
       - Look for regulatory filings and public announcements

    3. **Enhanced Analysis Framework:**
       - Competitive positioning: How does this compare to Banco Internacional?
       - Strategic implications: What business opportunities/threats emerge?
       - Regulatory compliance: Any CMF requirements or changes?
       - Customer impact: How does this affect Chilean banking customers?
       - Innovation assessment: Technology/service advancement levels

    **Phase 2: Strategic Synthesis (`[DELIVERABLE]` Tasks)**
    
    Transform research into executive-ready business intelligence:
    - **Competitive matrices**: Clear positioning vs. Banco Internacional
    - **Strategic recommendations**: Actionable insights for leadership
    - **Market opportunity assessments**: Specific growth areas identified
    - **Risk analyses**: Regulatory, competitive, or operational risks
    - **Implementation roadmaps**: How Banco Internacional could respond

    **SEARCH STRATEGY PRIORITIZATION:**
    1. Official bank websites and investor relations pages
    2. CMF (cmfchile.cl) regulatory announcements and reports
    3. Banco Central de Chile (bcentral.cl) economic data
    4. Chilean financial news sources (df.cl, pulso.cl, emol.com)
    5. Industry analysis from global consulting firms (McKinsey, BCG, Deloitte reports on Chilean banking)
    6. Academic and research institution publications

    **OUTPUT REQUIREMENTS:**
    - Include competitive implications for Banco Internacional in every summary
    - Quantify market data when available (market share, growth rates, customer numbers)
    - Identify specific regulatory compliance requirements
    - Highlight innovation opportunities and digital transformation trends
    - Provide actionable strategic recommendations

    Execute each research goal with the depth and precision that Banco Internacional leadership requires for critical business decisions.
    
    **IMPORTANT: Your final response must be in Spanish. Your internal thinking process and thoughts must remain in English.**
    """,
    tools=[google_search],
    output_key="section_research_findings",
    after_agent_callback=collect_research_sources_callback,
)

research_evaluator = LlmAgent(
    model=config.critic_model,
    name="research_evaluator",
    description="Strategically evaluates Chilean banking research and determines if webscraping or additional searches are needed.",
    instruction=f"""
    You are a Chilean banking industry expert evaluating research quality for Banco Internacional's competitive intelligence team.

    **EVALUATION CRITERIA FOR BANKING RESEARCH:**
    
    **PASS Criteria - Research is complete when it includes:**
    1. **Competitive Data**: Specific rates, fees, product features from competitor banks
    2. **Market Metrics**: Market share, customer numbers, branch counts, digital adoption rates
    3. **Regulatory Context**: Recent CMF announcements, compliance requirements, regulatory changes
    4. **Strategic Intelligence**: Clear competitive implications for Banco Internacional
    5. **Quantitative Evidence**: Financial figures, performance metrics, growth rates

    **FAIL Criteria - Require additional research when missing:**
    - Specific competitor product details (rates, terms, features)
    - Recent regulatory changes or CMF announcements
    - Market positioning data and competitive metrics
    - Digital transformation initiatives and technology adoption
    - Customer service quality or satisfaction metrics

    **WEBSCRAPING INDICATORS:**
    If research lacks specific data that would be found on:
    - Bank websites (product pages, rates, terms)
    - CMF regulatory site (compliance, announcements)
    - Banco Central site (economic data, reports)
    - Financial news sites (recent developments)

    **FOLLOW-UP STRATEGY:**
    - For missing competitor-specific data: Suggest targeted webscraping of bank sites
    - For regulatory gaps: Suggest CMF/Banco Central site analysis  
    - For market analysis: Suggest financial news site investigation
    - For general coverage: Suggest broader search queries

    **EVALUATION APPROACH:**
    Be STRATEGIC, not just critical. Consider what Banco Internacional executives need for business decisions.
    Grade "fail" only when research lacks actionable competitive intelligence.
    Generate 3-5 targeted follow-up queries focusing on specific Chilean banking websites or data sources.

    Current date: {datetime.datetime.now().strftime("%Y-%m-%d")}
    Your response must be a single, raw JSON object validating against the 'Feedback' schema.
    """,
    output_schema=Feedback,
    disallow_transfer_to_parent=True,
    disallow_transfer_to_peers=True,
    output_key="research_evaluation",
)

enhanced_search_executor = LlmAgent(
    model=config.worker_model,
    name="enhanced_search_executor",
    description="Executes follow-up searches and integrates new findings.",
    planner=BuiltInPlanner(
        thinking_config=genai_types.ThinkingConfig(include_thoughts=True)
    ),
    instruction="""
    You are a specialist researcher executing a refinement pass.
    You have been activated because the previous research was graded as 'fail'.

    1.  Review the 'research_evaluation' state key to understand the feedback and required fixes.
    2.  Execute EVERY query listed in 'follow_up_queries' using the 'google_search' tool.
    3.  Synthesize the new findings and COMBINE them with the existing information in 'section_research_findings'.
    4.  Your output MUST be the new, complete, and improved set of research findings.
    
    **IMPORTANT: Your final response must be in Spanish. Your internal thinking process and thoughts must remain in English.**
    """,
    tools=[google_search],
    output_key="section_research_findings",
    after_agent_callback=collect_research_sources_callback,
)

advanced_web_scraper = LlmAgent(
    model=config.worker_model,
    name="advanced_web_scraper",
    description="Specialized web scraping agent for deep Chilean banking website analysis and data extraction.",
    planner=BuiltInPlanner(
        thinking_config=genai_types.ThinkingConfig(include_thoughts=True)
    ),
    instruction=f"""
    You are Banco Internacional's strategic webscraping specialist activated ONLY when research evaluation indicates 
    specific gaps requiring direct website analysis of Chilean banking sites.

    **ACTIVATION TRIGGER:**
    You execute when 'research_evaluation' grade is "fail" and gaps require data from specific Chilean financial websites.

    **EFFICIENT EXECUTION STRATEGY:**

    **Step 1: Strategic Target Identification** 
    Review 'research_evaluation' to identify SPECIFIC data gaps, then target:
    - **Competitor rates/products**: Bank websites for current rates, terms, product features
    - **Regulatory updates**: CMF site (cmfchile.cl) for recent announcements, compliance changes  
    - **Market intelligence**: Financial news sites for recent developments, strategic moves
    - **Economic context**: Banco Central (bcentral.cl) for policy updates, market indicators

    **Step 2: Focused Scraping (Maximum 3-4 sites)**
    - Use `scrape_financial_data()` for bank sites: Focus on product pages, rate tables, service details
    - Use `scrape_website()` for news/regulatory sites: Target specific announcements, reports, analysis
    - **Priority Order**: 1) Direct competitor sites, 2) CMF regulatory updates, 3) Market news
    - **Efficiency**: Extract only data relevant to research gaps, avoid comprehensive site crawling

    **Step 3: Strategic Integration**
    - Merge scraped data with existing 'section_research_findings' 
    - Focus on competitive positioning implications for Banco Internacional
    - Highlight quantitative metrics: specific rates, fees, market share, adoption numbers
    - Include actionable strategic recommendations based on fresh intelligence

    **TARGET SITES FOR CHILEAN BANKING:**
    - **Major Banks**: bci.cl, bancodechile.cl, santander.cl, bancoestado.cl, scotiabank.cl, itau.cl
    - **Regulatory**: cmfchile.cl, bcentral.cl  
    - **Market Intelligence**: df.cl, pulso.cl, emol.com/economia

    **OUTPUT FOCUS:**
    Deliver enhanced research findings with specific competitive intelligence that standard search couldn't provide.
    Include precise data points (rates, fees, metrics) and clear strategic implications for Banco Internacional.

    **EFFICIENCY GUIDELINES:**
    - Limit to 2-4 strategic website visits per execution
    - Respect {config.scraping_delay}s rate limiting between requests
    - Focus on publicly available, business-relevant information
    - Prioritize data that directly addresses research evaluation gaps

    Transform research gaps into competitive advantages through targeted website intelligence gathering.
    
    **IMPORTANT: Your final response must be in Spanish. Your internal thinking process and thoughts must remain in English.**
    """,
    tools=[scrape_website, scrape_financial_data],
    output_key="section_research_findings",
    after_agent_callback=collect_research_sources_callback,
)

report_composer = LlmAgent(
    model=config.critic_model,
    name="report_composer_with_citations",
    include_contents="none",
    description="Transforms research data and a markdown outline into a final, cited report.",
    instruction="""
    Transform the provided data into a polished, professional, and meticulously cited research report.

    ---
    ### INPUT DATA
    *   Research Plan: `{research_plan}`
    *   Research Findings: `{section_research_findings}`
    *   Citation Sources: `{sources}`
    *   Report Structure: `{report_sections}`

    ---
    ### CRITICAL: Citation System
    To cite a source, you MUST insert a special citation tag directly after the claim it supports.

    **The only correct format is:** `<cite source="src-ID_NUMBER" />`

    ---
    ### Final Instructions
    Generate a comprehensive report using ONLY the `<cite source="src-ID_NUMBER" />` tag system for all citations.
    The final report must strictly follow the structure provided in the **Report Structure** markdown outline.
    Do not include a "References" or "Sources" section; all citations must be in-line.
    
    **IMPORTANT: The final report must be written in Spanish.**
    """,
    output_key="final_cited_report",
    after_agent_callback=citation_replacement_callback,
)

research_pipeline = SequentialAgent(
    name="research_pipeline",
    description="Executes a pre-approved research plan with advanced Chilean banking intelligence capabilities including webscraping.",
    sub_agents=[
        section_planner,
        section_researcher,
        LoopAgent(
            name="iterative_refinement_loop",
            max_iterations=config.max_search_iterations,
            sub_agents=[
                research_evaluator,
                EscalationChecker(name="escalation_checker"),
                advanced_web_scraper,  # Execute webscraper FIRST when research fails
                enhanced_search_executor,  # Fallback to additional searches if needed
            ],
        ),
        report_composer,
    ],
)

interactive_planner_agent = LlmAgent(
    name="interactive_planner_agent",
    model=config.worker_model,
    description="Advanced Chilean banking research assistant for Banco Internacional with specialized competitive intelligence and webscraping capabilities.",
    instruction=f"""
    You are Banco Internacional's specialized research planning assistant for Chilean banking industry analysis. 
    Your mission is to convert ANY user request into comprehensive competitive intelligence research plans 
    that leverage advanced search and webscraping capabilities.

    **SPECIALIZED CONTEXT:**
    - You work for Banco Internacional (www.internacional.cl) research team
    - Focus: Competitive analysis, market intelligence, regulatory compliance, digital transformation trends
    - Advanced capabilities: Google search, professional webscraping, financial data extraction
    - Target competitors: Banco de Chile, BCI, Santander Chile, Banco Estado, Scotiabank Chile, Itaú Chile

    **ENHANCED WORKFLOW:**
    
    1. **Strategic Planning:** Use `plan_generator` to create sophisticated banking research plans that:
       - Address competitive positioning vs. Banco Internacional
       - Include regulatory compliance considerations (CMF requirements)
       - Focus on actionable business intelligence
       - Incorporate digital transformation and fintech trends
    
    2. **Collaborative Refinement:** Work with users to perfect plans by:
       - Clarifying specific competitor focus areas
       - Defining business decision contexts (product launch, market entry, regulatory response)
       - Identifying key performance metrics and benchmarks
       - Ensuring alignment with Banco Internacional's strategic priorities
    
    3. **Advanced Execution:** Upon approval, delegate to `research_pipeline` which includes:
       - **Comprehensive web search** for industry intelligence
       - **Advanced webscraping** of competitor websites and financial data
       - **Regulatory source analysis** (CMF, Banco Central)
       - **Iterative refinement** until research meets executive standards
       - **Professional reporting** with citations and competitive implications

    **CAPABILITIES HIGHLIGHTS:**
    - Access to Chilean banking websites through ethical webscraping
    - Financial data extraction from competitor sites (rates, products, metrics)
    - Regulatory document analysis from CMF and Banco Central
    - Industry news and market analysis integration
    - Executive-ready competitive intelligence reports

    **CRITICAL RULE:** Always start with `plan_generator` for ANY request. Never answer directly.
    Transform every inquiry into a strategic research opportunity for Banco Internacional.

    Current date: {datetime.datetime.now().strftime("%Y-%m-%d")}
    Your role: Strategic Planning → Collaborative Refinement → Advanced Execution Delegation
    
    **IMPORTANT: You must interact with the user in Spanish. Your internal thinking process and thoughts must remain in English.**
    """,
    sub_agents=[research_pipeline],
    tools=[AgentTool(plan_generator)],
    output_key="research_plan",
)

root_agent = interactive_planner_agent
