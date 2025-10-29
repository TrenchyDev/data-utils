from utils.validators import is_email

def test_valid_email():
    assert is_email("user@example.com")
    assert not is_email("not-an-email")

# updated: 315
