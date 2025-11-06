from utils.date_helpers import now_utc, parse_iso

def test_now_utc():
    dt = now_utc()
    assert dt is not None

def test_parse_iso():
    dt = parse_iso("2025-01-15T10:30:00")
    assert dt.year == 2025
    assert dt.month == 1

# updated: 326
