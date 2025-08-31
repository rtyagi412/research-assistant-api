from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

def now_utc() -> datetime:
    return datetime.now(timezone.utc)

def ist_zone(tz_name: str) -> ZoneInfo:
    return ZoneInfo(tz_name)

def utc_window_for_submitted_date(hours: int=24) -> tuple[datetime, datetime]:
    end = now_utc()
    start = end - timedelta(hours=hours)
    return start, end

def arxiv_submitted_range_param(start: datetime, end: datetime) -> str:
    # arXiv expects [YYYYMMDDHHMM+TO+YYYYMMDDHHMM] in GMT/UTC
    fmt = "%Y%m%d%H%M"
    return f"[{start.strftime(fmt)}+TO+{end.strftime(fmt)}]"