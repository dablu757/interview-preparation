'''
# 981. Time Based Key-Value Store

## Problem
Design a time-based key-value store that supports:

- `set(key, value, timestamp)`
- `get(key, timestamp)`

For `get()`, return the value associated with the largest timestamp that is less
than or equal to the given timestamp.

If no such timestamp exists, return `""`.

---

# My Approach
Use a dictionary:

```
self.map = {}
```

For each key, store a sorted list of `(timestamp, value)` pairs.

For `get()`, do binary search to find the rightmost timestamp `<= target`.

# 🔴 Mistakes to Remember

1. `append()` returns `None`, so never do:

```
self.map[key] = self.map[key].append((timestamp, value))
```

Use:

```
self.map[key].append((timestamp, value))
```

2. Store in the order you search:

```
(timestamp, value)
```

not `(value, timestamp)`.

3. `get()` is not searching for an exact timestamp. It must find the largest timestamp `<= target`.

4. This is the rightmost-valid binary search pattern:

```
if values[mid][0] <= timestamp:
    res = values[mid][1]
    l = mid + 1
else:
    r = mid - 1
```

# Complexity
- `set()`: `O(1)` amortized
- `get()`: `O(log n)` per key
- Space: `O(n)`
'''


class TimeMap:
    def __init__(self):
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map:
            self.map[key] = []
        self.map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.map:
            return ""

        values = self.map[key]
        l, r = 0, len(values) - 1
        res = ""

        while l <= r:
            mid = l + (r - l) // 2

            if values[mid][0] <= timestamp:
                res = values[mid][1]
                l = mid + 1
            else:
                r = mid - 1

        return res

