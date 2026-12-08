class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        dp = [[0,0] for _ in range(n)]

        for i in range(n-1, -1, -1):
            for buy in [True, False]:
                if buy:
                    dp[i][True] = max(
                        dp[(i+1)%n][False] - prices[i],  # Buy now
                        dp[(i+1)%n][True]  # Buy later
                    )
                else:
                    dp[i][False] = max(
                        dp[(i+2)%n][True] + prices[i],  # Sell at current price
                        dp[(i+1)%n][False]  # Wait for better price
                    )

        return dp[0][True]
