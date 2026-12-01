class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        ans = set()
        nums.sort()

        def dfs(i, path):
            if i == n:
                ans.add(tuple(path))
                return
            
            # Skip
            dfs(i+1, path)

            # Include
            path.append(nums[i])
            dfs(i+1, path)
            path.pop()

        dfs(0, [])
        return list(ans)
