from utils.string_helpers import sanitize, truncate, slugify

def test_sanitize():
    assert sanitize("  Hello ") == "hello"
    assert sanitize("TEST") == "test"

def test_truncate():
    assert truncate("short") == "short"
    assert len(truncate("x" * 200)) == 100

def test_slugify():
    assert slugify("Hello World!") == "hello-world"
    assert slugify("  Foo  Bar  ") == "foo-bar"

# updated: 335
