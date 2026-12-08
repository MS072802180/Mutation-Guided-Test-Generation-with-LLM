"""Least-recently-used cache (stateful class)."""


class LRUCache:
    """Key-value cache holding at most `capacity` entries.

    - capacity must be >= 1, otherwise ValueError.
    - get(key, default=None): returns the value and marks the key as most
      recently used; returns default if the key is absent.
    - put(key, value): inserts or updates and marks the key most recently used.
      When inserting a new key into a full cache, the least recently used key
      is evicted first.
    - hits and misses count get() calls that found / did not find the key.
    - hit_rate(): hits / (hits + misses), or 0.0 before any get().
    """

    def __init__(self, capacity: int):
        if capacity < 1:
            raise ValueError("capacity must be >= 1")
        self.capacity = capacity
        self._data = {}
        self.hits = 0
        self.misses = 0

    def get(self, key, default=None):
        if key not in self._data:
            self.misses += 1
            return default
        self.hits += 1
        value = self._data.pop(key)
        self._data[key] = value
        return value

    def put(self, key, value) -> None:
        if key in self._data:
            self._data.pop(key)
        elif len(self._data) >= self.capacity:
            oldest = next(iter(self._data))
            del self._data[oldest]
        self._data[key] = value

    def __len__(self) -> int:
        return len(self._data)

    def keys(self) -> list:
        """Keys from least to most recently used."""
        return list(self._data)

    def hit_rate(self) -> float:
        total = self.hits + self.misses
        if total == 0:
            return 0.0
        return self.hits / total
