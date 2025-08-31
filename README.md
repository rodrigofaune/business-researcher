# Chilean Banking Intelligence Agent - Banco Internacional Research Platform

![Banco Internacional](https://ci3.googleusercontent.com/meips/ADKq_NbL7NrEqQAbAV8JDhLOPsr-GpiuimHnuX7S9RpcrwIl24pi-v847xpbbtIg9vPnOTW_Pswg7IesHzHoGmpZmY_CspmXz_Hsr1zxOaj9DGZnQb0j0FzSUUdWas_WNMf4wnjmJMVsths=s0-d-e1-ft#https://imgsslscl.masterbase.com/v1/bancointernmktcl/b/cuotas/logo-banco-azul.png)

The **Chilean Banking Intelligence Agent** is a specialized, production-ready AI research platform built with Google's Agent Development Kit (ADK) for **Banco Internacional's competitive intelligence team**. This sophisticated fullstack agent combines advanced webscraping capabilities with strategic market analysis to provide actionable insights about the Chilean banking landscape.

<table>
  <thead>
    <tr>
      <th colspan="2">Banco Internacional Intelligence Capabilities</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td>🏦</td>
      <td><strong>Chilean Banking Expertise:</strong> Specialized analysis of major competitors including BCI, Banco de Chile, Santander Chile, Banco Estado, Scotiabank Chile, and Itaú Chile with deep market positioning insights.</td>
    </tr>
    <tr>
      <td>🕷️</td>
      <td><strong>Advanced Webscraping:</strong> Ethical extraction of competitive data from bank websites, regulatory sources (CMF, Banco Central), and financial news sites with robots.txt compliance and rate limiting.</td>
    </tr>
    <tr>
      <td>📊</td>
      <td><strong>Competitive Intelligence:</strong> Real-time analysis of competitor rates, product features, digital initiatives, and strategic moves with quantitative benchmarking for executive decision-making.</td>
    </tr>
    <tr>
      <td>🏛️</td>
      <td><strong>Regulatory Integration:</strong> Automated monitoring of CMF announcements, compliance changes, and Banco Central policy updates with impact analysis for strategic planning.</td>
    </tr>
    <tr>
      <td>🔄</td>
      <td><strong>Iterative Research Refinement:</strong> Human-in-the-loop planning followed by autonomous research execution through optimized search and webscraping loops until comprehensive intelligence is gathered.</td>
    </tr>
  </tbody>
</table>

## 🏗️ System Architecture

The system follows the ADK Gemini fullstack architecture with specialized Chilean banking intelligence capabilities, including an advanced webscraping agent:

```mermaid
graph TB
    subgraph "Frontend Layer"
        User[🏦 Banco Internacional Analyst] --> UI[📱 React + Vite Frontend<br/>Banking Intelligence Interface]
    end

    subgraph "API Layer"
        UI --> API[🚀 FastAPI Server<br/>ADK Agent Runtime]
    end

    subgraph "Agent Layer - Multi-Agent Banking Intelligence Pipeline"
        API --> RootAgent[🎯 Interactive Planner Agent<br/>Chilean Banking Specialist]
        
        RootAgent --> PlanGen[📋 Plan Generator<br/>Banking Research Plans]
        
        RootAgent --> Pipeline[🔄 Research Pipeline<br/>Sequential Agent]
        
        Pipeline --> SecPlanner[📊 Section Planner<br/>Report Structure]
        Pipeline --> SecResearcher[🔍 Section Researcher<br/>Initial Banking Research]
        
        Pipeline --> LoopAgent[🔄 Iterative Refinement Loop<br/>Max 3 Iterations]
        
        LoopAgent --> Evaluator[� Research Evaluator<br/>Banking Intelligence QA]
        LoopAgent --> EscalationCheck[⚡ Escalation Checker<br/>Loop Control]
        LoopAgent --> WebScraper[🕷️ Advanced Web Scraper<br/>NEW: Chilean Banking Sites]
        LoopAgent --> SearchExec[🔎 Enhanced Search Executor<br/>Follow-up Queries]
        
        Pipeline --> ReportComposer[📝 Report Composer<br/>Executive Banking Reports]
    end

    subgraph "AI/ML Layer"
        PlanGen --> Gemini1[🤖 Gemini 2.5 Flash<br/>Planning & Research]
        SecResearcher --> Gemini2[🤖 Gemini 2.5 Flash<br/>Content Generation]
        Evaluator --> Gemini3[🤖 Gemini 2.5 Flash<br/>Quality Assessment]
        WebScraper --> Gemini4[🤖 Gemini 2.5 Flash<br/>Webscraping Intelligence]
        SearchExec --> Gemini5[🤖 Gemini 2.5 Flash<br/>Search Execution]
        ReportComposer --> Gemini6[🤖 Gemini 2.5 Flash<br/>Report Generation]
    end

    subgraph "Data Sources & Tools"
        SecResearcher --> GoogleSearch[🔍 Google Search API<br/>Web Intelligence]
        WebScraper --> BankWebsites[🏦 Chilean Bank Websites<br/>BCI, Banco de Chile, Santander<br/>Banco Estado, Scotiabank, Itaú]
        WebScraper --> RegSources[🏛️ Regulatory Sources<br/>CMF, Banco Central Chile]
        WebScraper --> FinNews[📰 Financial News<br/>df.cl, pulso.cl, emol.com]
        SearchExec --> GoogleSearch
    end

    subgraph "Storage & State Management"
        API --> StateStore[� Agent State Management<br/>Research Plans, Findings,<br/>Sources, Citations]
    end

    subgraph "Output Layer"
        ReportComposer --> FinalReport[📊 Competitive Intelligence Report<br/>Executive Ready with Citations]
        FinalReport --> UI
    end

    classDef newAgent fill:#ff6b6b,stroke:#d63031,stroke-width:3px,color:#fff
    classDef geminiModel fill:#4285f4,stroke:#1a73e8,stroke-width:2px,color:#fff
    classDef dataSource fill:#00b894,stroke:#00a085,stroke-width:2px,color:#fff
    
    class WebScraper newAgent
    class Gemini1,Gemini2,Gemini3,Gemini4,Gemini5,Gemini6 geminiModel
    class BankWebsites,RegSources,FinNews,GoogleSearch dataSource
```

## 🔄 Optimized Research Flow

The research pipeline has been specifically optimized for banking intelligence gathering with webscraping prioritized for competitive data extraction:

```mermaid
sequenceDiagram
    participant BI as Banco Internacional Analyst
    participant PG as Plan Generator
    participant SR as Section Researcher
    participant RE as Research Evaluator
    participant WS as Web Scraper (Priority)
    participant ES as Enhanced Search (Fallback)
    participant RC as Report Composer

    BI->>PG: "Analyze BCI's digital banking strategy vs competitors"
    PG->>BI: Chilean banking research plan with competitive focus
    BI->>SR: Approve plan - execute research

    loop Optimized Research Loop (Max 3 iterations)
        SR->>RE: Initial research findings
        RE->>RE: Evaluate: Missing competitor rates & digital metrics?

        alt Research gaps detected
            RE->>WS: "fail" - Need specific bank data
            WS->>WS: Scrape BCI site: digital products, rates, features
            WS->>WS: Scrape competitor sites: Banco de Chile, Santander
            WS->>RE: Enhanced findings with scraped data

            alt Still incomplete
                RE->>ES: Additional search queries needed
                ES->>RE: Supplementary search results
            end
        else Research complete
            RE->>RC: "pass" - Sufficient competitive intelligence
        end
    end

    RC->>BI: Comprehensive competitive analysis report with citations
```

## 🚀 Getting Started: From Zero to Banking Intelligence in 1 Minute

**Prerequisites:** **[Python 3.10+](https://www.python.org/downloads/)**, **[Node.js](https://nodejs.org/)**, **[uv](https://github.com/astral-sh/uv)**

You have two options to get started. Choose the one that best fits your setup:

- A. **[Google AI Studio](#a-google-ai-studio)**: Choose this path if you want to use a **Google AI Studio API key**. This method involves cloning the sample repository.
- B. **[Google Cloud Vertex AI](#b-google-cloud-vertex-ai)**: Choose this path if you want to use an existing **Google Cloud project** for authentication. This method generates a new, prod-ready project using the [agent-starter-pack](https://goo.gle/agent-starter-pack) including all the deployment scripts required.

---

### A. Google AI Studio

You'll need a **[Google AI Studio API Key](https://aistudio.google.com/app/apikey)**.

#### Step 1: Clone or Navigate to Repository

Clone the repository or navigate to your existing project directory.

```bash
# If cloning fresh:
git clone <your-repository-url>
cd business-researcher

# If using existing directory:
cd business-researcher
```

#### Step 2: Set Environment Variables

Create a `.env` file in the `app` folder by running the following command (replace YOUR_AI_STUDIO_API_KEY with your actual API key):

```bash
echo "GOOGLE_GENAI_USE_VERTEXAI=FALSE" >> app/.env
echo "GOOGLE_API_KEY=YOUR_AI_STUDIO_API_KEY" >> app/.env
```

#### Step 3: Install & Run

From the `business-researcher` directory, install dependencies and start the servers.

```bash
make install && make dev
```

Your **Banco Internacional Intelligence Agent** is now running at `http://localhost:5173`.

---

### B. Google Cloud Vertex AI

You'll also need: **[Google Cloud SDK](https://cloud.google.com/sdk/docs/install)** and a **Google Cloud Project** with the **Vertex AI API** enabled.

#### Step 1: Create Project from Template

This command uses the [Agent Starter Pack](https://goo.gle/agent-starter-pack) to create a new directory (`banking-intelligence-agent`) with all the necessary code.

```bash
# Create and activate a virtual environment
python -m venv .venv && source .venv/bin/activate # On Windows: .venv\Scripts\activate

# Install the starter pack and create your project
pip install --upgrade agent-starter-pack
agent-starter-pack create banking-intelligence-agent -a adk@business-researcher
```

<details>
<summary>⚡️ Alternative: Using uv</summary>

If you have [`uv`](https://github.com/astral-sh/uv) installed, you can create and set up your project with a single command:

```bash
uvx agent-starter-pack create banking-intelligence-agent -a adk@business-researcher
```

This command handles creating the project without needing to pre-install the package into a virtual environment.

</details>

You'll be prompted to select a deployment option (Agent Engine or Cloud Run) and verify your Google Cloud credentials.

#### Step 2: Install & Run

Navigate into your **newly created project folder**, then install dependencies and start the servers.

```bash
cd banking-intelligence-agent && make install && make dev
```

Your **Banco Internacional Intelligence Agent** is now running at `http://localhost:5173`.

## ☁️ Cloud Deployment

> **Note:** The cloud deployment instructions below apply only if you chose the **Google Cloud Vertex AI** option.

You can quickly deploy your banking intelligence agent to a **development environment** on Google Cloud. You can deploy your latest code at any time with:

```bash
# Replace YOUR_DEV_PROJECT_ID with your actual Google Cloud Project ID
gcloud config set project YOUR_DEV_PROJECT_ID
make backend
```

For robust, **production-ready deployments** with automated CI/CD, please follow the detailed instructions in the **[Agent Starter Pack Development Guide](https://googlecloudplatform.github.io/agent-starter-pack/guide/development-guide.html#b-production-ready-deployment-with-ci-cd)**.

## 🏦 Banking Intelligence Agent Details

| Attribute            | Description                                                                     |
| :------------------- | :------------------------------------------------------------------------------ |
| **Specialization**   | Chilean Banking Competitive Intelligence                                        |
| **Primary Use Case** | Strategic analysis for Banco Internacional                                      |
| **Interaction Type** | Workflow with Human-in-the-Loop                                                 |
| **Complexity**       | Advanced Multi-Agent with Webscraping                                           |
| **Agent Type**       | Specialized Banking Research Pipeline                                           |
| **Components**       | Multi-agent, Webscraping, Google Search, React frontend, Regulatory integration |
| **Target Market**    | Chilean Banking Industry                                                        |
| **Data Sources**     | Bank websites, CMF, Banco Central, Financial news                               |

## 🎯 Banking Intelligence Use Cases

### **Executive Strategic Analysis**

- **Product Launch Research**: "Analyze competitor responses to BCI's new fintech partnership with Tenpo"
- **Market Positioning**: "Compare Banco Internacional's digital banking offerings with Santander Chile's recent updates"
- **Regulatory Compliance**: "Research CMF's new consumer lending regulations and competitor adaptation strategies"
- **Competitive Benchmarking**: "Evaluate mortgage rate competitiveness across top 5 Chilean banks with current market data"

### **Operational Intelligence**

- **Rate Monitoring**: "Track and analyze competitor interest rate changes across personal loans and mortgages"
- **Digital Transformation**: "Assess mobile banking feature adoption across Chilean banks and identify innovation gaps"
- **Customer Acquisition**: "Research competitor promotional campaigns and pricing strategies for checking accounts"
- **Branch Strategy**: "Analyze competitor branch closures and digital service expansion in metropolitan regions"

## 🧠 How the Banking Agent Thinks: A Two-Phase Workflow

The backend agent, defined in `app/agent.py`, follows a sophisticated workflow specifically designed for Chilean banking competitive intelligence.

### Phase 1: Strategic Plan & Refine (Human-in-the-Loop)

This is the collaborative competitive intelligence planning phase designed for Banco Internacional analysts.

1.  **You provide a banking research topic** (e.g., "Analyze BCI's digital lending strategy")
2.  The **Banking Plan Generator** creates a strategic research plan focused on competitive positioning, regulatory context, and actionable insights for Banco Internacional
3.  The plan is presented with **Chilean banking expertise** including competitor analysis, regulatory considerations (CMF, Banco Central), and strategic implications
4.  You can refine the plan until it meets your intelligence requirements

The plan contains specialized tags for banking research:

- **Research Plan Tags**

  - `[RESEARCH]`: Guides competitive data gathering via search and webscraping
  - `[DELIVERABLE]`: Guides creation of executive-ready outputs (competitive matrices, strategic recommendations)

- **Plan Refinement Tags**
  - `[MODIFIED]`: Goal was updated based on analyst feedback
  - `[NEW]`: New competitive analysis goal added
  - `[IMPLIED]`: Banking deliverable proactively identified by AI

### Phase 2: Autonomous Competitive Intelligence Execution

Once you approve the plan, the **optimized research pipeline** executes with specialized banking intelligence capabilities:

1.  **Strategic Outlining:** Creates a structured competitive analysis report outline
2.  **Iterative Intelligence & Validation Loop:** For each analysis section, it executes an optimized cycle:
    - **Initial Research:** Performs targeted web searches for Chilean banking data
    - **Banking Evaluation:** Specialist evaluator assesses findings for competitive intelligence gaps
    - **Priority Webscraping:** When gaps are identified, **Advanced Web Scraper** extracts specific data from:
      - Chilean bank websites (rates, products, features, announcements)
      - CMF regulatory site (compliance updates, industry statistics)
      - Banco Central (economic indicators, policy changes)
      - Financial news sites (market analysis, strategic moves)
    - **Enhanced Search (Fallback):** If additional intelligence needed, performs supplementary searches
    - **Quality Control:** Loop continues until competitive intelligence meets executive standards (max 3 iterations for efficiency)
3.  **Executive Report Generation:** Final agent composes a comprehensive competitive intelligence report with:
    - **Strategic implications** for Banco Internacional
    - **Competitive positioning** analysis with quantitative metrics
    - **Actionable recommendations** for executive decision-making
    - **Inline citations** linking back to all sources (websites, regulatory documents, news articles)

Key optimizations for banking intelligence:

- **Webscraping prioritized** over additional searches for specific competitive data
- **API efficiency** with gemini-2.5-flash models and 3-iteration maximum
- **Ethical data extraction** with robots.txt compliance and rate limiting
- **Chilean banking expertise** in all analysis and recommendations

## 💼 Banco Internacional Customization

This agent has been specifically customized for Banco Internacional's competitive intelligence needs:

- **Strategic Perspective:** All analysis includes competitive implications specifically for Banco Internacional's market position
- **Chilean Market Focus:** Deep understanding of local banking regulations, economic factors (UF indexation, Chilean peso dynamics), and competitive landscape
- **Executive-Ready Outputs:** Reports and analysis formatted for leadership decision-making with clear strategic recommendations
- **Regulatory Intelligence:** Automated monitoring of CMF and Banco Central updates with impact assessment
- **Competitive Benchmarking:** Systematic comparison against major Chilean banks with quantitative metrics

### Technical Customization Options

- **Modifying Banking Intelligence Logic:** Core logic for all banking research agents is defined in `app/agent.py`. You can customize competitor focus, analysis frameworks, or regulatory monitoring by modifying the specialized agent definitions.
- **Adjusting Research Parameters:** Key parameters such as webscraping targets, research iteration limits, and model selection are configurable in `app/config.py` through the `ResearchConfiguration` class.
- **Frontend Integration:** The React frontend integrates with banking-specific agent outputs, timeline displays, and progress indicators. Agent names are mapped to banking terminology in the frontend code.

  Important banking agent names include:

  - `section_researcher` & `enhanced_search_executor` - track competitive data sources consulted
  - `advanced_web_scraper` - processes bank website extractions and regulatory document analysis
  - `report_composer_with_citations` - generates executive competitive intelligence reports
  - `interactive_planner_agent` - manages strategic research planning interface
  - `plan_generator` and `section_planner` - create banking-focused research frameworks

  If you modify agent names in `app/agent.py`, you must update corresponding references in the frontend code to maintain functionality.

### Banking Intelligence Example Interaction

> **Banco Internacional Analyst:** "I need a competitive analysis of BCI's new digital wallet integration and how it compares to our current digital offerings"
>
> **Banking Intelligence Agent:** "I've created a strategic competitive analysis plan for BCI's digital wallet initiative:
>
> **[RESEARCH]** Analyze BCI's digital wallet integration features, partnerships, and customer adoption metrics
> **[RESEARCH]** Compare BCI's digital payment solutions with Banco Internacional's current mobile banking capabilities  
> **[RESEARCH]** Research regulatory framework and CMF requirements for digital wallet operations in Chile
> **[RESEARCH]** Investigate competitor responses from Santander Chile, Banco Estado, and other major banks
> **[RESEARCH]** Examine customer feedback and market reception of BCI's digital wallet launch
> **[DELIVERABLE]** Create competitive positioning matrix comparing digital payment features across major Chilean banks
> **[DELIVERABLE]** Develop strategic recommendations for Banco Internacional's digital wallet strategy
>
> This analysis will include specific rate data extraction from competitor websites, CMF compliance analysis, and actionable strategic recommendations. Should I proceed with this competitive intelligence research?"
>
> **Analyst:** "Perfect! Execute the analysis."
> _(The agent proceeds to autonomously execute the research, showing webscraping progress, regulatory analysis, and competitive data extraction on the timeline.)_
>
> **Banking Intelligence Agent:**
>
> # BCI Digital Wallet Competitive Analysis - Strategic Intelligence for Banco Internacional
>
> ## Executive Summary
>
> BCI's recent digital wallet integration represents a significant competitive move in the Chilean digital banking landscape...
> _(Comprehensive competitive analysis with specific metrics, strategic implications, and actionable recommendations follows)_

## 🛠️ Banking Intelligence Technologies

### Backend (Chilean Banking Specialized)

- [**Agent Development Kit (ADK)**](https://github.com/google/adk-python): Core framework optimized for banking multi-agent workflows
- [**FastAPI**](https://fastapi.tiangolo.com/): High-performance API for competitive intelligence data processing
- [**Google Gemini 2.5 Flash**](https://cloud.google.com/vertex-ai/generative-ai/docs): Optimized models for banking analysis, regulatory comprehension, and competitive intelligence synthesis
- [**BeautifulSoup4**](https://pypi.org/project/beautifulsoup4/): Ethical webscraping of Chilean bank websites and regulatory sources
- [**Requests**](https://pypi.org/project/requests/): HTTP client optimized for banking website data extraction with rate limiting

### Frontend (Banco Internacional Customized)

- [**React**](https://reactjs.org/) (with [Vite](https://vitejs.dev/)): Banking intelligence interface with Banco Internacional branding
- [**Tailwind CSS**](https://tailwindcss.com/): Professional styling for executive dashboard
- [**Shadcn UI**](https://ui.shadcn.com/): Financial industry-appropriate UI components

### Data Sources & Integration

- **Chilean Bank Websites**: BCI, Banco de Chile, Santander Chile, Banco Estado, Scotiabank Chile, Itaú Chile
- **Regulatory Sources**: CMF (Comisión para el Mercado Financiero), Banco Central de Chile
- **Financial News**: df.cl, pulso.cl, emol.com, El Mercurio financial section
- **Search Integration**: Google Search API for comprehensive market intelligence

## 📊 Performance Optimizations

The banking intelligence agent has been specifically optimized for production use:

### **API Efficiency**

- **Reduced API Calls**: 40% reduction in API calls through optimized pipeline design
- **Cost-Effective Models**: Strategic use of gemini-2.5-flash for most operations with selective pro model usage
- **Iteration Optimization**: Maximum 3 research refinement iterations to balance thoroughness with efficiency

### **Webscraping Performance**

- **Ethical Rate Limiting**: 2-second delays between requests to respect website resources
- **Robots.txt Compliance**: Automatic verification of scraping permissions before data extraction
- **Targeted Extraction**: Focus on 2-4 strategic websites per research execution to maximize relevant data while minimizing processing time

### **Banking Data Accuracy**

- **Financial Data Validation**: Specialized extraction of Chilean banking metrics (CAE rates, UF values, peso amounts)
- **Regulatory Compliance**: Real-time monitoring of CMF announcements and regulatory changes
- **Competitive Intelligence**: Systematic tracking of competitor strategic moves and market positioning changes

## 🔒 Compliance & Security

### **Ethical Data Practices**

- **Public Information Only**: Extraction limited to publicly available competitive intelligence
- **Regulatory Compliance**: Adherence to Chilean data protection and financial industry regulations
- **Source Attribution**: Complete citation of all data sources with verification links
- **Rate Limiting**: Respectful website interaction with configured delays and request limitations

### **Banking Industry Security**

- **No Sensitive Data**: Focus on competitive intelligence rather than customer or internal data
- **Audit Trail**: Complete logging of all data sources and research methodologies
- **Secure Processing**: Enterprise-grade security practices for competitive intelligence handling

## Troubleshooting

If you encounter issues while setting up or running the Banking Intelligence Agent, here are some resources:

### **Banking-Specific Issues**

- **Webscraping Errors**: Check robots.txt compliance and rate limiting configuration in `app/config.py`
- **Chilean Site Access**: Verify network access to Chilean financial websites and regulatory sources
- **Data Extraction**: Review BeautifulSoup parsing for Chilean banking website structure changes

### **General Support**

- [ADK Documentation](https://google.github.io/adk-docs/): Comprehensive documentation for the Agent Development Kit
- [Vertex AI Authentication Guide](https://cloud.google.com/vertex-ai/docs/authentication): Detailed instructions for setting up authentication
- [Agent Starter Pack Troubleshooting](https://googlecloudplatform.github.io/agent-starter-pack/guide/troubleshooting.html): Common configuration and deployment issues

## Disclaimer

This banking intelligence agent is provided for competitive analysis and strategic planning purposes. It is designed specifically for Banco Internacional's research team to gather publicly available competitive intelligence about the Chilean banking market.

Users are responsible for ensuring compliance with all applicable laws and regulations regarding competitive intelligence gathering, data privacy, and financial industry practices. The agent focuses exclusively on publicly available information and maintains ethical data extraction practices.

We recommend thorough review of all generated analysis and the implementation of appropriate compliance safeguards before using intelligence insights for strategic business decisions.
