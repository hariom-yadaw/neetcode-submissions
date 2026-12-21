class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        n = len(cost)
        if n == 0:
            return 0
        if n == 1:
            return cost[0]
        
        dp = [0] * (n + 1)
        dp[0] = 0
        dp[1] = 0
        dp[2] = min(cost[0], cost[1])


        for i in range(3, n +1):
            dp[i] = min(cost[i -2] + dp[i -2], cost[i -1] + dp[i - 1])
        return dp[n]
        
        
        