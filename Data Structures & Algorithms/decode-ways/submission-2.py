class Solution:
    def numDecodings(self, s: str) -> int:
        # let dp[i] be the number of ways to decode substring up to ith position. length of s
        n=len(s)
        dp=[0]*(n+1)
        dp[0]=1
        dp[1]=int(s[0]!="0")
        for i in range(2,n+1):
            if s[i-1]!="0":
                dp[i]+=dp[i-1]
            if 10<=int(s[i-2:i])<=26:
                dp[i]+=dp[i-2]
        return dp[n]



