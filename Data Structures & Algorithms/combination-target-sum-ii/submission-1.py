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
            j = i + 1
            while j < n and candidates[j] == candidates[i]:
                j += 1

            dfs(j, path, total)


        dfs(0, [], 0)
        return ans
