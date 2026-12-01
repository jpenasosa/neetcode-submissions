from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid), len(grid[0])
        fresh = 0
        q = deque()

        def spread(r, c):
            q.appendleft((r + 1, c))
            q.appendleft((r - 1, c))
            q.appendleft((r, c + 1))
            q.appendleft((r, c - 1))

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 1:
                    fresh += 1
                elif grid[r][c] == 2:
                    spread(r, c)
        
        if not q and fresh:
            return -1


        print(q)
        ans = 0
        while fresh and q:
            for _ in range(len(q)):
                r, c = q.pop()
                if r not in range(rows) or c not in range(cols) or grid[r][c] != 1:
                    continue

                fresh -= 1
                grid[r][c] = 2
                spread(r, c)
            
            ans += 1

        return ans if not fresh else -1