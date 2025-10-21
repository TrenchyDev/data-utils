# data-utils

A collection of Python utility functions for common data processing tasks.

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```python
from utils.string_helpers import sanitize, slugify
from utils.date_helpers import now_utc, parse_iso
from utils.http_client import get, post
from utils.cache import SimpleCache
```

## Modules

- `utils/string_helpers` - String manipulation & sanitization
- `utils/date_helpers` - Date/time formatting & parsing
- `utils/file_helpers` - File I/O (JSON, CSV, text)
- `utils/http_client` - Simple HTTP client wrapper
- `utils/cache` - In-memory TTL cache
- `utils/validators` - Input validation helpers

## Testing

```bash
python -m pytest tests/
```

## License

MIT
