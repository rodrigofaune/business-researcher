# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Setup & Installation
- `make install` - Install dependencies (installs uv if missing, runs `uv sync` and `npm --prefix frontend install`)
- `uv sync` - Install Python dependencies
- `npm --prefix frontend install` - Install frontend dependencies

### Development
- `make dev` - Start both backend and frontend development servers concurrently
- `make dev-backend` - Start only the backend server (`uv run adk api_server app --allow_origins="*"`)  
- `make dev-frontend` - Start only the frontend server (`npm --prefix frontend run dev`)
- `make playground` - Launch ADK web playground at port 8501

### Code Quality
- `make lint` - Run full linting suite (codespell, ruff check/format, mypy)
- `uv run ruff check . --diff` - Check code style issues
- `uv run ruff format . --check --diff` - Check code formatting
- `uv run mypy .` - Run type checking
- `uv run codespell` - Check for spelling errors

### Frontend
- `npm --prefix frontend run build` - Build frontend for production (`tsc -b && vite build`)
- `npm --prefix frontend run lint` - Lint frontend code with ESLint
- `npm --prefix frontend run preview` - Preview production build

## Architecture Overview

This is a **Chilean Banking Intelligence Agent** built with the Google Agent Development Kit (ADK) that specializes in competitive intelligence research for Banco Internacional. The platform combines advanced agentic workflows with ethical webscraping capabilities to analyze the Chilean financial services market.

### Backend Architecture (`/app`)
- **Framework**: FastAPI + Google ADK 
- **Main Entry**: `app/agent.py` contains specialized banking intelligence workflow
- **Configuration**: `app/config.py` contains `ResearchConfiguration` optimized for banking research
- **Webscraping**: `app/tools/webscraping_tool.py` provides ethical web data extraction

### Specialized Agent Components
1. **`interactive_planner_agent`** (root agent) - Banking intelligence planning specialist
2. **`plan_generator`** - Creates Chilean banking research plans with regulatory focus
3. **`research_pipeline`** - Executes banking intelligence through specialized sub-agents:
   - `section_planner` - Creates competitive analysis report outlines
   - `section_researcher` - Initial research on Chilean financial institutions
   - `advanced_web_scraper` - **NEW** Specialized banking website data extraction
   - `research_evaluator` - Evaluates banking intelligence quality
   - `enhanced_search_executor` - Enhanced search for missing banking data
   - `report_composer_with_citations` - Executive-level banking reports with citations

### Banking-Specific Features
- **Ethical Webscraping**: Robots.txt compliance, rate limiting, Chilean bank optimization
- **Regulatory Intelligence**: CMF (Comisión para el Mercado Financiero) monitoring
- **Competitive Analysis**: Real-time competitor data extraction and analysis
- **Executive Reporting**: Strategic recommendations with market insights
- **Data Sources**: Specialized handlers for Chilean banking websites, regulatory portals

### Frontend Architecture (`/frontend`)
- **Framework**: React + Vite + TypeScript
- **Styling**: Tailwind CSS + Shadcn UI components with Banco Internacional branding
- **Key Components**: 
  - `WelcomeScreen.tsx` - Banking intelligence interface with sample queries
  - `ActivityTimeline.tsx` - Banking research progress tracking
  - `ChatMessagesView.tsx` - Competitive intelligence chat interface
  - `InputForm.tsx` - Banking research query input
  - `App.tsx` - Banking agent name mappings and website tracking

### Two-Phase Banking Intelligence Workflow
1. **Phase 1 - Banking Research Planning**: User specifies intelligence topic → agent creates banking-focused research plan → user approves/refines
2. **Phase 2 - Execute Intelligence Gathering**: Agent autonomously executes through:
   - Initial competitive research
   - **Ethical webscraping of Chilean bank sites**
   - Research quality evaluation
   - Enhanced search if needed
   - Executive report composition

### Important Agent Names for Banking Frontend Integration
Banking-specialized agent mappings in `frontend/src/App.tsx`:
- `advanced_web_scraper` - Tracks Chilean bank websites scraped
- `section_researcher` & `enhanced_search_executor` - Track research websites
- `report_composer_with_citations` - Processes banking intelligence reports
- `interactive_planner_agent` - Updates banking research planning messages
- `plan_generator` and `section_planner` - Banking intelligence timeline labels

### Banking Intelligence Configuration
- **Models**: Optimized for banking research - `gemini-2.5-flash` for efficiency
- **Performance**: Reduced iterations (3 max) to prevent API overload during intensive scraping
- **Authentication**: Supports Google AI Studio API keys and Google Cloud Vertex AI
- **Webscraping**: Rate-limited ethical scraping with Chilean banking site optimization
- **Regulatory Compliance**: Built-in robots.txt checking and respectful crawling

### Chilean Banking Data Sources
The platform is optimized for these Chilean financial institutions:
- **Major Banks**: BCI, Santander Chile, Banco Estado, Banco de Chile
- **Regulatory Bodies**: CMF, Banco Central de Chile
- **Fintech Companies**: Chilean digital banking and fintech landscape
- **Market Data**: Interest rates, product comparisons, digital initiatives

### Development Environment Setup
- **Python**: Requires 3.10+ (managed via uv)
- **Node.js**: Required for React frontend
- **Dependencies**: Banking-specific packages in `pyproject.toml`
  - `beautifulsoup4>=4.12.0` - Web scraping
  - `requests>=2.31.0` - HTTP requests for bank sites
  - `lxml>=4.9.0` - HTML/XML parsing
- **Linting**: Configured for banking code standards

### Key Files for Banking Intelligence
- `app/agent.py` - Complete banking intelligence agent definitions
- `app/tools/webscraping_tool.py` - Ethical banking website scraper
- `app/config.py` - Banking research optimization configuration  
- `frontend/src/components/WelcomeScreen.tsx` - Banco Internacional branded interface
- `pyproject.toml` - Banking dependencies and tool configuration
- `Makefile` - Banking development workflow automation

### Banking Research Guidelines
When working with this codebase:
1. **Ethical Scraping**: Always respect robots.txt and implement rate limiting
2. **Regulatory Compliance**: Consider CMF regulations in all banking research
3. **Data Privacy**: Handle Chilean banking data with appropriate security measures
4. **Performance**: Monitor API usage during intensive scraping operations
5. **Quality**: Maintain high standards for banking intelligence accuracy