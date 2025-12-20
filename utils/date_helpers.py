from datetime import datetime, timezone, timedelta

def now_utc():
    return datetime.now(timezone.utc)

def parse_iso(date_str):
    return datetime.fromisoformat(date_str)

def days_ago(n):
    return now_utc() - timedelta(days=n)

def format_relative(dt):
    diff = now_utc() - dt
    if diff.days > 0:
        return f"{diff.days}d ago"
    hours = diff.seconds // 3600
    return f"{hours}h ago"

# updated: 375
