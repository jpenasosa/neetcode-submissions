from collections import defaultdict

class TimeMap:

    def __init__(self):
        self.map = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.map[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        values = self.map[key]
        if not values:
            return ""

        lo, hi = 0, len(values) - 1
        while lo + 1 < hi:
            mid = (lo+hi)//2
            ts, value = values[mid]
            if ts > timestamp:
                hi = mid - 1
            else:
                lo = mid

        ts, value = values[hi]
        if ts > timestamp:
            ts, value = values[lo]

        return value if ts <= timestamp else ""
