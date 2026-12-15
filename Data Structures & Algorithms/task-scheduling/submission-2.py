import heapq
from collections import Counter

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        if n == 0:
            return len(tasks)

        counts = Counter(tasks)

        max_count = 0
        max_tasks = 0
        for count in counts.values():
            if count >= max_count:
                max_tasks = max_tasks + 1 if count == max_count else 1
                max_count = count

        turns = (max_count - 1)*(n + 1) + max_tasks
        return max(turns, len(tasks))
