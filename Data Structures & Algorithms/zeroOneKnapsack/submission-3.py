class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        n=len(profit)
        dp=[[0]*(capacity+1) for i in range(n+1)] #let dp[i][j] be the maximal profit of using first i items, with capacity j, the final answer is dp[n][capacity]
        # for j in range(capacity+1): #对于dp[0][j]使用0个背包肯定max profit是0
        #     dp[0][j]=0
        # for i in range(n+1):
        #     dp[i][0]=0  #对于capaticy是0，dp[i][0]肯定是0
        for i in range(1,n+1):
            for j in range(1,capacity+1):
                if j-weight[i-1]>=0:
                    dp[i][j]=max(dp[i-1][j],profit[i-1]+dp[i-1][j-weight[i-1]])
                else:
                    dp[i][j]=dp[i-1][j]
        return dp[n][capacity]
        
