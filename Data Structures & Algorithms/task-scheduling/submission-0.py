import heapq
from collections import defaultdict

class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        counts = defaultdict(int)
        for task in tasks:
            counts[task] += 1
        
        heap = []
        for task, count in counts.items():
            heapq.heappush_max(heap, (count, task))

        m = n + 1
        turns = 0
        while heap and heap[0][0] > 1:
            q = []
            for _ in range(m):
                if not heap:
                    break

                count, task = heapq.heappop_max(heap)
                count -= 1
                if count:
                    q.append((count, task))
                
            for count, task in q:
                heapq.heappush_max(heap, (count, task))

            turns += m

        return turns + len(heap)
