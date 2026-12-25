class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        if sum(nums)%2==1:
            return False
        target=int(sum(nums)/2)
        n=len(nums)
        dp=[[False]*(target+1) for i in range(n+1)]
        dp[0][0]=True
        for i in range(n+1):
            dp[i][0]=True
        for i in range(1,n+1):
            for j in range(target+1):
                if j-nums[i-1]>=0:
                    dp[i][j]=dp[i-1][j] or dp[i-1][j-nums[i-1]]
                else:
                    dp[i][j]=dp[i-1][j]
        
        return dp[n][target]