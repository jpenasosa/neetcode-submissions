from collections import defaultdict
import bisect


class TimeMap:

    def __init__(self):
        self.times = defaultdict(list)
        self.map = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.times[key].append(timestamp)
        self.map[(key, timestamp)] = value

    def get(self, key: str, timestamp: int) -> str:
        times = self.times[key]
        if not times:
            return ""

        idx = bisect.bisect_right(times, timestamp) - 1
        if idx < 0:
            return ""

        time = times[idx]
        return self.map[(key, time)]
