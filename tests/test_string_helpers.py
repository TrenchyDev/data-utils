from utils.string_helpers import sanitize, truncate

def test_sanitize():
    assert sanitize("  Hello ") == "hello"
    assert sanitize("TEST") == "test"

def test_truncate():
    assert truncate("short") == "short"
    assert len(truncate("x" * 200)) == 100

# updated: 293
