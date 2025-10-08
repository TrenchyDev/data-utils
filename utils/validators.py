import re

def is_email(text):
    return bool(re.match(r"^[\w.-]+@[\w.-]+\.\w+$", text))

# updated: 286
