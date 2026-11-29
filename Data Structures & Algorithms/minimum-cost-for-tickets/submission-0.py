class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        n = max(days) + 1
        travels = [False]*n
        for day in days:
            travels[day] = True

        dp = [0]*n
        for i in range(1, n):
            dp[i] = dp[i-1]
            if travels[i]:
                dp[i] = min(
                    costs[0] + dp[i-1], # 1-day ticket
                    costs[1] + dp[max(i-7, 0)],  # 7-day ticket
                    costs[2] + dp[max(i-30, 0)]  # 30-day ticket
                )

        return dp[-1]
