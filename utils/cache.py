import time
import threading

class SimpleCache:
    def __init__(self, ttl=300, max_size=1000):
        self._store = {}
        self._ttl = ttl
        self._max_size = max_size
        self._lock = threading.Lock()

    def get(self, key):
        with self._lock:
            if key in self._store:
                val, ts = self._store[key]
                if time.time() - ts < self._ttl:
                    return val
                del self._store[key]
            return None

    def set(self, key, value):
        with self._lock:
            if len(self._store) >= self._max_size:
                self._evict()
            self._store[key] = (value, time.time())

    def _evict(self):
        oldest = min(self._store, key=lambda k: self._store[k][1])
        del self._store[oldest]

    def clear(self):
        with self._lock:
            self._store.clear()

# updated: 378
