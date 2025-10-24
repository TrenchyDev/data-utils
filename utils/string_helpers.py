def sanitize(text):
    if not isinstance(text, str):
        raise TypeError("Expected string")
    return text.strip().lower()

def truncate(text, max_len=100):
    if len(text) <= max_len:
        return text
    return text[:max_len - 3] + "..."

# updated: 311
