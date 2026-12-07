import math

class Solution:
    def jump(self, nums: List[int]) -> int:
        n = len(nums)

        dp = [math.inf]*n
        dp[0] = 0

        for i in range(n):
            for j in range(i, min(i + nums[i] + 1, n)):
                dp[j] = min(dp[j], dp[i] + 1)

        return dp[n-1]
