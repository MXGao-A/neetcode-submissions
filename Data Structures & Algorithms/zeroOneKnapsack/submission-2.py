class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        n = len(profit)
        dp = [[0] * (capacity + 1) for i in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for s in range(capacity + 1):
                dp[i][s] = dp[i + 1][s]

                if s >= weight[i]:
                    dp[i][s] = max(
                        dp[i][s],
                        profit[i] + dp[i + 1][s - weight[i]]
                    )

        return dp[0][capacity]
