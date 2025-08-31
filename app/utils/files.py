from __future__ import annotations
from pathlib import Path
import re
from datetime import datetime, timezone

def safe_name(s: str) -> str:
    return re.sub(r"[^a-zA-Z0-9._-]+", "_", s)

def dated_dir(base: Path) -> Path:
    today = datetime.now(timezone.utc).date().isoformat()
    p = base / today
    p.mkdir(parents=True, exist_ok=True)
    return p
