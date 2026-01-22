import re

def is_email(text):
    return bool(re.match(r"^[\w.-]+@[\w.-]+\.\w+$", text))

def is_url(text):
    return bool(re.match(r"^https?://[\w.-]+", text))

def is_uuid(text):
    pattern = r"^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$"
    return bool(re.match(pattern, text, re.IGNORECASE))

# updated: 414
