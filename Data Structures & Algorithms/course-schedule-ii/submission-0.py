from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adj = [[] for _ in range(numCourses)]
        indegree = [0] * numCourses

        for a, b in prerequisites:
            adj[b].append(a)
            indegree[a] += 1

        q = deque()
        for b in range(numCourses):
            if indegree[b] == 0:
                q.appendleft(b)

        ans = []
        while q:
            b = q.pop()
            ans.append(b)

            for a in adj[b]:
                indegree[a] -= 1
                if indegree[a] == 0:
                    q.appendleft(a)

        if len(ans) < numCourses:
            return []
        return ans