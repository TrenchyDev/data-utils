def sanitize(text):
    if not isinstance(text, str):
        raise TypeError("Expected string")
    return text.strip().lower()

# updated: 144
