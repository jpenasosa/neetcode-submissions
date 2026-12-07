class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        n = len(candidates)
        candidates.sort()
        ans = []

        def dfs(i, path, total):
            if total == target:
                ans.append(path.copy())
                return

            if i == n or total > target:
                return

            # Use current num
            num = candidates[i]
            path.append(num)
            dfs(i+1, path, total + num)
            path.pop()

            # Skip current num, and don't use duplicates
            while i + 1 < n and candidates[i] == candidates[i+1]:
                i += 1

            dfs(i+1, path, total)


        dfs(0, [], 0)
        return ans
