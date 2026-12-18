class Solution:
    def partition(self, s: str) -> List[List[str]]:
        if not s:
            return []

        n = len(s)
        ans = []
        path = []

        def dfs(i):
            if i == n:
                ans.append(path.copy())
                return

            for j in range(i, n):
                substr = s[i:j+1]
                if substr == substr[::-1]:
                    path.append(substr)
                    dfs(j+1)
                    path.pop()

        dfs(0)
        return ans
