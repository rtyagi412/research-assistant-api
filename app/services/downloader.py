from __future__ import annotations
import logging
from pathlib import Path
import httpx
from tenacity import retry, stop_after_attempt, wait_exponential_jitter
from app.core.config import settings

logger = logging.getLogger(__name__)

@retry(stop=stop_after_attempt(3), wait=wait_exponential_jitter(1, 8))
async def download_pdf(url: str, dest:Path) -> Path:
    headers = {"User-Agent": settings.user_agent}
    async with httpx.AsyncClient(timeout=settings.http_timeout_seconds, headers=headers, follow_redirects=True) as client:
        logger.info("Downloading PDF", extra={"url": url, "dest": str(dest)})

        try:
            async with client.stream("GET", url) as response:
                response.raise_for_status()
                dest.parent.mkdir(parents=True, exist_ok=True)
                with dest.open("wb") as f:
                    async for chunk in response.aiter_bytes():
                        f.write(chunk)
        except httpx.HTTPError as e:
            logger.exception("HTTP error while downloading PDF", extra={"url": url, "dest": str(dest)})
            raise e

        logger.info("Saved PDF", extra={"bytes": dest.stat().st_size, "file": str(dest)})

        return dest