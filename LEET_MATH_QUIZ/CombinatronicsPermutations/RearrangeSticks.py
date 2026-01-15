MOD = 10**9 + 7

class Solution:
    def rearrangeSticks(self, n, k):
        dp = [[0] * (k + 1) for _ in range(n + 1)]
        dp[0][0] = 1  # base case

        for i in range(1, n + 1):
            for j in range(1, k + 1):
                dp[i][j] = (dp[i-1][j-1] + (i-1) * dp[i-1][j]) % MOD

        return dp[n][k]



s = Solution()
print(s.rearrangeSticks(3, 2))   # 3
print(s.rearrangeSticks(5, 5))   # 1
print(s.rearrangeSticks(20, 11)) # 647427950
