class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        cache = {}

        def dfs(i, last_buy):
            args = (i, last_buy)
            if i >= n:
                return 0
            
            if args in cache:
                return cache[args]

            if last_buy is None or prices[i] <= last_buy:
                res = dfs(i + 1, prices[i])
                cache[args] = res
                return res

            # current price must be greater than we bought at
            gain = prices[i] - last_buy
            res = max(
                gain + dfs(i + 2, None),
                dfs(i + 1, last_buy)
            )
            cache[args] = res
            return res

        return dfs(0, None)
        

