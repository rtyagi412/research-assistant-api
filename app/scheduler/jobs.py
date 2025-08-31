from __future__ import annotations
import logging
from app.services.arxiv_client import fetch_entries
from app.utils.files import dated_dir, safe_name
from app.core.config import settings
from app.services.downloader import download_pdf
from app.utils.common import extract_arxiv_id

logger = logging.getLogger(__name__)

async def fetch_daily_pdfs(dry_run: bool = False) -> dict:
    entries = await fetch_entries()

    target_dir = dated_dir(settings.download_dir)
    saved = []
    for entry in entries:
        pdf = entry.get("pdf")
        if not pdf:
            continue


        arxiv_id = safe_name(extract_arxiv_id((entry.get("id") or "")))
        dest = target_dir / f"{arxiv_id}.pdf"

        if dry_run:
            logger.info("DRY RUN would fetch", extra={"pdf": pdf, "dest": str(dest)})
        else:
            await download_pdf(pdf, dest)
            saved.append(str(dest))

    result = {"found": len(entries), "saved":len(saved), "dir": str(target_dir)}

    logger.info("Job completed", extra=result)

    return result


