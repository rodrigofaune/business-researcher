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

"""WebScraping tools specialized for Chilean banking research."""

import logging
import time
from urllib.parse import urljoin, urlparse
from urllib.robotparser import RobotFileParser

import requests
from bs4 import BeautifulSoup
from google.adk.tools import ToolContext

logger = logging.getLogger(__name__)

# Chilean banking and financial sites that commonly allow scraping
FINANCIAL_SITES_CHILE = [
    "sbif.cl",
    "cmfchile.cl",
    "bcentral.cl",
    "internacional.cl",
    "bci.cl",
    "santander.cl",
    "bancoestado.cl",
    "scotiabank.cl",
    "itau.cl",
    "bancoparis.cl",
    "consorcio.cl",
    "bancofalabella.cl",
    "ripley.cl",
    "elmercurio.com",
    "df.cl",
    "pulso.cl",
    "emol.com",
]


def _check_robots_txt(url: str) -> bool:
    """Check if the URL is allowed to be scraped according to robots.txt."""
    try:
        parsed_url = urlparse(url)
        robots_url = f"{parsed_url.scheme}://{parsed_url.netloc}/robots.txt"

        rp = RobotFileParser()
        rp.set_url(robots_url)
        rp.read()

        # Check with a research-focused user agent
        return rp.can_fetch("*", url) or rp.can_fetch("research-bot", url)
    except Exception as e:
        logger.warning(f"Could not check robots.txt for {url}: {e}")
        # Be conservative - if we can't check, don't scrape
        return False


def _is_financial_site(url: str) -> bool:
    """Check if the URL is from a known financial site in Chile."""
    parsed_url = urlparse(url)
    domain = parsed_url.netloc.lower()

    return any(site in domain for site in FINANCIAL_SITES_CHILE)


def scrape_website(url: str, tool_context: ToolContext) -> dict:
    """
    Scrape content from a website with respect for robots.txt and rate limiting.

    Optimized for Chilean banking and financial websites with responsible scraping practices.

    Args:
        url: The URL to scrape content from
        tool_context: ADK tool context for state access

    Returns:
        dict: Contains scraped content or error information
    """
    try:
        # Validate URL
        if not url or not url.startswith(("http://", "https://")):
            return {
                "status": "error",
                "error": "Invalid URL format. Must start with http:// or https://",
                "content": None,
            }

        # Check robots.txt compliance
        if not _check_robots_txt(url):
            return {
                "status": "error",
                "error": "Scraping not allowed according to robots.txt",
                "content": None,
            }

        # Rate limiting - respect the site
        last_request_time = tool_context.state.get("last_scrape_time", 0)
        current_time = time.time()
        if current_time - last_request_time < 2:  # 2 second delay minimum
            time.sleep(2 - (current_time - last_request_time))

        tool_context.state["last_scrape_time"] = time.time()

        # Set up headers for responsible scraping
        headers = {
            "User-Agent": "Mozilla/5.0 (compatible; BancoInternacionalResearchBot/1.0; +https://internacional.cl/research)",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
            "Accept-Language": "es-CL,es;q=0.8,en;q=0.5",
            "Accept-Encoding": "gzip, deflate",
            "Connection": "keep-alive",
            "Upgrade-Insecure-Requests": "1",
        }

        # Make request with timeout
        response = requests.get(url, headers=headers, timeout=10, allow_redirects=True)
        response.raise_for_status()

        # Parse content
        soup = BeautifulSoup(response.content, "html.parser")

        # Remove unwanted elements
        for element in soup(["script", "style", "nav", "footer", "header", "sidebar"]):
            element.decompose()

        # Extract text content
        text_content = soup.get_text()
        # Clean up whitespace
        clean_text = " ".join(text_content.split())

        # Extract title
        title_tag = soup.find("title")
        title = title_tag.get_text().strip() if title_tag else "No title found"

        # Extract links for potential follow-up
        links = []
        for link_tag in soup.find_all("a", href=True):
            if hasattr(link_tag, "get") and callable(link_tag.get):
                href = link_tag.get("href")
                link_text = link_tag.get_text().strip()
                if href and link_text:
                    full_url = urljoin(url, str(href))
                    links.append({"text": link_text, "url": full_url})

        # Limit content size to prevent overwhelming the LLM
        if len(clean_text) > 8000:
            clean_text = clean_text[:8000] + "... [Content truncated]"

        return {
            "status": "success",
            "title": title,
            "content": clean_text,
            "url": url,
            "links": links[:20],  # Limit to first 20 links
            "error": None,
            "word_count": len(clean_text.split()),
        }

    except requests.exceptions.RequestException as e:
        logger.error(f"Request error scraping {url}: {e}")
        return {
            "status": "error",
            "error": f"Request failed: {e!s}",
            "content": None,
        }
    except Exception as e:
        logger.error(f"Unexpected error scraping {url}: {e}")
        return {
            "status": "error",
            "error": f"Scraping failed: {e!s}",
            "content": None,
        }


def scrape_financial_data(url: str, tool_context: ToolContext) -> dict:
    """
    Specialized scraping for Chilean financial websites with enhanced data extraction.

    Focuses on extracting financial data, tables, and structured information commonly
    found on banking and financial institution websites in Chile.

    Args:
        url: URL to scrape financial data from
        tool_context: ADK tool context for state access

    Returns:
        dict: Enhanced financial data extraction results
    """
    try:
        # First do basic scraping
        basic_result = scrape_website(url, tool_context)

        if basic_result["status"] != "success":
            return basic_result

        # Re-parse for enhanced financial data extraction
        headers = {
            "User-Agent": "Mozilla/5.0 (compatible; BancoInternacionalResearchBot/1.0; +https://internacional.cl/research)",
            "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
        }

        response = requests.get(url, headers=headers, timeout=10)
        soup = BeautifulSoup(response.content, "html.parser")

        # Extract financial tables
        tables = []
        table_tags = soup.find_all("table")
        for table in table_tags:
            if hasattr(table, "find_all") and callable(table.find_all):
                table_data = []
                rows = table.find_all("tr")
                for row in rows:
                    if hasattr(row, "find_all") and callable(row.find_all):
                        cells = row.find_all(["td", "th"])
                        if cells:
                            row_data = [cell.get_text().strip() for cell in cells]
                            table_data.append(row_data)
                if table_data:
                    tables.append(table_data)

        # Look for common financial indicators
        financial_keywords = [
            "tasa",
            "interés",
            "CAE",
            "UF",
            "peso",
            "dólar",
            "comisión",
            "patrimonio",
            "activos",
            "pasivos",
            "utilidad",
            "ganancia",
            "rentabilidad",
            "ROE",
            "ROA",
            "Basilea",
            "capital",
            "reservas",
            "provisiones",
            "cartera",
            "crédito",
            "colocaciones",
            "depósitos",
            "sucursal",
            "digital",
            "app",
            "online",
        ]

        # Extract paragraphs containing financial keywords
        financial_content = []
        for p in soup.find_all(["p", "div", "span"]):
            text = p.get_text().strip()
            if any(keyword in text.lower() for keyword in financial_keywords):
                if len(text) > 20 and len(text) < 500:  # Reasonable length
                    financial_content.append(text)

        # Look for numeric data (rates, percentages, amounts)
        import re

        numeric_data = []
        content = basic_result["content"]
        # Pattern for percentages, rates, and monetary amounts
        patterns = [
            r"\d+[,.]?\d*\s*%",  # Percentages
            r"UF\s+\d+[,.]?\d*",  # UF values
            r"\$\s*\d+(?:[.,]\d{3})*(?:[.,]\d{2})?",  # Chilean pesos
            r"USD\s*\d+[,.]?\d*",  # USD amounts
            r"CAE\s*\d+[,.]?\d*%?",  # CAE rates
        ]

        for pattern in patterns:
            matches = re.findall(pattern, content, re.IGNORECASE)
            numeric_data.extend(matches)

        # Enhance the result
        enhanced_result = basic_result.copy()
        enhanced_result.update(
            {
                "financial_tables": tables[:5],  # Limit to first 5 tables
                "financial_highlights": financial_content[
                    :10
                ],  # Top 10 relevant paragraphs
                "numeric_data": list(set(numeric_data)),  # Remove duplicates
                "is_financial_site": _is_financial_site(url),
                "extraction_type": "financial",
            }
        )

        return enhanced_result

    except Exception as e:
        logger.error(f"Error in financial scraping for {url}: {e}")
        # Fall back to basic scraping result
        basic_result = scrape_website(url, tool_context)
        basic_result["extraction_type"] = "basic_fallback"
        basic_result["financial_error"] = str(e)
        return basic_result
