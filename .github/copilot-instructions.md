# Copilot Instructions for Chilean Banking Intelligence Agent - Banco Internacional

## Architecture Overview

This is a **Chilean Banking Intelligence Agent** built with the Google Agent Development Kit (ADK) that specializes in competitive intelligence research for Banco Internacional. The platform combines sophisticated agentic workflows with **ethical webscraping capabilities** to analyze the Chilean financial services market. The architecture follows a **two-phase banking intelligence workflow**: human-in-the-loop planning followed by autonomous research execution with web scraping.

### Key Components

- **Backend (`/app`)**: FastAPI + Google ADK with banking intelligence pipeline
- **Frontend (`/frontend`)**: React + Vite + TypeScript with Banco Internacional branding
- **Agent Pipeline**: Sequential and loop-based agents with banking research focus and ethical webscraping
- **Webscraping Module**: `app/tools/webscraping_tool.py` for Chilean banking site data extraction

## Critical Banking Development Patterns

### Banking Agent Architecture in `app/agent.py`

**Banking Intelligence Hierarchy**: All agents are specialized for Chilean banking research:

```python
interactive_planner_agent (banking intelligence planning specialist)
└── plan_generator (Chilean banking research plans with regulatory focus)
└── research_pipeline
    ├── section_planner (competitive analysis report outlines)
    ├── section_researcher (Chilean financial institutions research)
    ├── LoopAgent: iterative_refinement_loop (max 3 iterations - optimized)
    │   ├── advanced_web_scraper (NEW - ethical banking website extraction)
    │   ├── research_evaluator (banking intelligence quality evaluation)
    │   ├── EscalationChecker (stops loop on quality pass)
    │   └── enhanced_search_executor (missing banking data searches)
    └── report_composer_with_citations (executive banking reports)
```

**Banking State Management**: Specialized state keys for banking intelligence:

- `research_plan` - Banking goals with [RESEARCH]/[DELIVERABLE] prefixes
- `section_research_findings` - Chilean banking competitive data
- `scraped_banking_data` - Ethical webscraping results from bank sites
- `research_evaluation` - Banking intelligence quality assessment
- `final_cited_report` - Executive banking reports with `<cite source="src-ID"/>` tags

### Banking Frontend-Backend Integration

**Banking Agent Name Mapping**: Frontend `getEventTitle()` function in `App.tsx` maps banking agents:

```typescript
case "advanced_web_scraper":
    return "🕷️ Banking Website Data Extraction";
case "section_researcher":
    return "🔍 Chilean Banking Research";
case "plan_generator":
    return "📋 Banking Intelligence Planning";
```

**Critical**: Banking agent names in `app/agent.py` must match frontend switch cases.

**Banking Citation System**: Processes Chilean banking sources via custom `<cite source="src-ID"/>` tags:

1. Collects sources from both web searches AND ethical webscraping
2. Banking agents embed `<cite source="src-ID"/>` tags in reports
3. Callback converts to clickable links for regulatory/competitor sites

### Banking Configuration Patterns

**Optimized Banking Model Configuration** in `app/config.py`:

```python
@dataclass
class ResearchConfiguration:
    critic_model: str = "gemini-2.5-flash"  # Optimized for banking efficiency
    worker_model: str = "gemini-2.5-flash"  # Reduced API load during scraping
    max_search_iterations: int = 3           # Reduced from 5 to prevent overload
```

**Chilean Banking Dependencies** in `pyproject.toml`:
```toml
dependencies = [
    "beautifulsoup4>=4.12.0",  # Banking website scraping
    "requests>=2.31.0",        # HTTP requests to bank sites
    "lxml>=4.9.0",            # HTML parsing optimization
]
```

**Authentication**: Dual-mode setup via environment variables:

- **AI Studio**: `GOOGLE_GENAI_USE_VERTEXAI=FALSE` + `GOOGLE_API_KEY` in `app/.env`
- **Vertex AI**: `GOOGLE_GENAI_USE_VERTEXAI=TRUE` (default) with Google Cloud auth

## Banking Development Workflows

### Essential Banking Commands

```bash
make install          # Install banking dependencies (uv + npm)
make dev             # Start banking intelligence servers
make dev-backend     # Banking agent API: uv run adk api_server app --allow_origins="*"
make dev-frontend    # Banking frontend: npm --prefix frontend run dev
make lint           # Banking code quality: codespell, ruff, mypy, eslint
```

### Key Banking Development Files

- `app/agent.py` - Banking intelligence agent definitions and core workflow
- `app/tools/webscraping_tool.py` - Ethical Chilean banking website scraper
- `app/config.py` - Banking research optimization configuration
- `frontend/src/App.tsx` - Banking frontend with Banco Internacional branding
- `frontend/src/components/WelcomeScreen.tsx` - Banking intelligence interface
- `Makefile` - Banking development automation

### Banking Testing Patterns

- Use `make playground` for banking agent testing at port 8501
- Frontend banking interface: `http://localhost:5173/app/`
- Test webscraping with Chilean banking sites (ethical compliance)
- Monitor API usage during intensive banking data extraction

## Banking-Specific Development Conventions

### Ethical Banking Webscraping Patterns

1. **Robots.txt Compliance**: Always check and respect Chilean bank robots.txt files
2. **Rate Limiting**: Implement delays between requests to prevent overloading
3. **Data Privacy**: Handle Chilean banking data with appropriate security measures
4. **Regulatory Compliance**: Consider CMF regulations in all scraping activities

### Banking Agent Design Patterns

1. **Banking Data Models**: Use Pydantic for Chilean financial data structures
2. **Banking Callbacks**: Specialized state management for banking intelligence
3. **Banking Loop Control**: Quality evaluation specific to financial data accuracy
4. **Banking-Data Separation**: Distinguish between public web data and scraped bank data

### Banking Frontend Integration Rules

- Banking agent progress via `messageEvents` with banking terminology
- Website count includes scraped Chilean bank sites
- Real-time banking research updates via SSE
- Banking agent names must match `getEventTitle()` banking mappings
- Track `advanced_web_scraper` website extraction counts

### Banking Citation and Source Management

- Sources from web searches AND ethical Chilean bank webscraping
- Banking-specific `<cite source="src-ID"/>` for regulatory/competitor citations
- Automatic conversion to clickable links for CMF, bank sites, financial portals
- Executive banking reports with inline regulatory citations

### Chilean Banking Data Sources

**Optimized for Chilean Financial Institutions:**
- **Major Banks**: BCI, Santander Chile, Banco Estado, Banco de Chile, Banco Internacional
- **Regulatory**: CMF, Banco Central de Chile, SBIF archives
- **Fintech**: Chilean digital banking and fintech landscape
- **Market Data**: Interest rates, mortgages, credit cards, digital services

### Banking Security Considerations

When developing banking intelligence features:
1. **Data Encryption**: Secure handling of scraped financial data
2. **Access Logging**: Track webscraping activities for compliance
3. **Rate Limiting**: Prevent overloading Chilean banking infrastructure
4. **Error Handling**: Graceful failures when bank sites are unavailable
5. **Privacy Compliance**: Respect Chilean financial data protection laws

When modifying this banking codebase, always consider:
- Ethical webscraping practices and Chilean banking site respect
- Regulatory compliance with CMF and Chilean financial regulations
- Performance impact of intensive banking data extraction
- Integration between banking agents, webscraping, and frontend displays
