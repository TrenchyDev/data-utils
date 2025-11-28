from utils.validators import is_email, is_url, is_uuid

def test_valid_email():
    assert is_email("user@example.com")
    assert not is_email("not-an-email")

def test_valid_url():
    assert is_url("https://example.com")
    assert not is_url("ftp://bad")

def test_valid_uuid():
    assert is_uuid("550e8400-e29b-41d4-a716-446655440000")
    assert not is_uuid("not-a-uuid")

# updated: 362
