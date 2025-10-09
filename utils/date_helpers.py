from datetime import datetime, timezone

def now_utc():
    return datetime.now(timezone.utc)

def parse_iso(date_str):
    return datetime.fromisoformat(date_str)

# updated: 287
