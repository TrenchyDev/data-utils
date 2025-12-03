def sanitize(text):
    if not isinstance(text, str):
        raise TypeError("Expected string")
    return text.strip().lower()

def truncate(text, max_len=100):
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."

def slugify(text):
    import re
    text = sanitize(text)
    return re.sub(r"[^a-z0-9]+", "-", text).strip("-")

# updated: 364
