from utils.string_helpers import sanitize

def test_sanitize():
    assert sanitize("  Hello ") == "hello"
    assert sanitize("TEST") == "test"

# updated: 105
