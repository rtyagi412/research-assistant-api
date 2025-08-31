import logging
from  contextlib import asynccontextmanager
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from fastapi import FastAPI
from app.core.app_logging import configure_logging
from app.scheduler.jobs import fetch_daily_pdfs
from app.routes.health import router as health_router
from apscheduler.triggers.interval import IntervalTrigger

logger = logging.getLogger(__name__)
scheduler = AsyncIOScheduler()

@asynccontextmanager
async def lifespan(_app: FastAPI):
    configure_logging()
    logger.info("Starting scheduler")

    #for testing purpose using interval trigger
    scheduler.add_job(fetch_daily_pdfs, trigger=IntervalTrigger(seconds=10), id="arxiv_daily_fetch")
    scheduler.start()
    yield
    logger.info("Shutting down scheduler")
    scheduler.shutdown()

app = FastAPI(lifespan=lifespan, title="arXiv Daily Fetcher", version="1.0.0")
app.include_router(health_router)

# Optional: lets you run `python -m app.main` during debugging
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app.main:app", host="127.0.0.1", port=8000, reload=True)

