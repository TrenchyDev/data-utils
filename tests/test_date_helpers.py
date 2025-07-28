from utils.date_helpers import now_utc

def test_now_utc():
    dt = now_utc()
    assert dt is not None

# updated: 220
