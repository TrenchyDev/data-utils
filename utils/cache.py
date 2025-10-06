import time

class SimpleCache:
    def __init__(self, ttl=300):
        self._store = {}
        self._ttl = ttl

    def get(self, key):
        if key in self._store:
            val, ts = self._store[key]
            if time.time() - ts < self._ttl:
                return val
            del self._store[key]
        return None

    def set(self, key, value):
        self._store[key] = (value, time.time())

# updated: 284
