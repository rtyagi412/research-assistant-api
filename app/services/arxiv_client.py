from __future__ import annotations
import logging
from datetime import datetime, timedelta, UTC
import httpx
import feedparser
from tenacity import retry, stop_after_attempt, wait_exponential_jitter
from app.core.config import settings
from  app.utils.time import utc_window_for_submitted_date, arxiv_submitted_range_param

logger = logging.getLogger(__name__)

def _build_search_query() -> str:
    """
    Build an arXiv API URL for multiple categories.
    Example output:
    https://export.arxiv.org/api/query?search_query=%28cat:cs.AI+OR+cat:cs.IR%29&max_results=5
    """
    categories = " OR ".join(f"cat:{c.strip()}" for c in settings.arxiv_categories)
    base = f"{categories}"
    return f"{base}"

def _date_range_last_day() -> str:
    now = datetime.now(UTC)
    yesterday = now - timedelta(days=1)
    return f"submittedDate:[{yesterday.strftime('%Y%m%d%H%M')} TO {now.strftime('%Y%m%d%H%M')}]"

def _query_params() -> dict[str,str|int]:

    return {
        "search_query": _build_search_query(),
        "max_results": settings.arxiv_max_results,
        "sortBy": "submittedDate"
    }

@retry(stop=stop_after_attempt(3), wait=wait_exponential_jitter(1, 8))
async def fetch_entries() -> list[dict]:
    headers = {"User-Agent": settings.user_agent}
    params = _query_params()

    async with httpx.AsyncClient(timeout=settings.http_timeout_seconds, headers=headers) as client:
        logger.info("Querying arXiv API", extra={"params": params})

        try:
            response = await client.get(settings.arxiv_api, params=params)
            response.raise_for_status()
            feed = feedparser.parse(response.text)
            entries = []

            for entry in feed.entries:
                pdf_href = None

                for link in entry.get("links", []):
                    if link.get("type") == "application/pdf" or str(link.get("href", "")).endswith(".pdf"):
                        pdf_href = link.get("href")
                        break

                entries.append({
                    "id": entry.get("id"),
                    "title": entry.get("title"),
                    "published": entry.get("published"),
                    "updated": entry.get("updated"),
                    "pdf": pdf_href,
                })
        except httpx.HTTPError as e:
            logger.exception("HTTP error while getting data from arxiv")
            raise e


        logger.info("Fetched %d entries from arXiv", len(entries))

        return entries




