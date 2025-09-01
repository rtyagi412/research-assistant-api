from __future__ import annotations



from fastapi import APIRouter, HTTPException
from app.scheduler.jobs import fetch_daily_pdfs
import logging

logger = logging.getLogger(__name__)
router = APIRouter()

@router.get("/health")
async def health():
    logger.info("Inside health check")
    return {"status": "ok"}

@router.post("/fetch/pdfs", status_code=200)
async def run_fetch(dry_run: bool = False):
    """Manual trigger for testing."""
    try:
        result = await fetch_daily_pdfs(dry_run=dry_run)
    except Exception as e:
        logger.error(e)
        raise HTTPException(status_code=500, detail=str(e))
    return result