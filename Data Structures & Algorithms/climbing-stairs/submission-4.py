class Solution:
    def climbStairs(self, n: int) -> int:
        if n < 3:
            return n
        
        # Base - case
        n1, n2 = 1, 2
        temp = 0
        for i in range(3, n + 1):
            temp = n1 + n2 
            n1 = n2
            n2 = temp
        
        return temp

    def climbStairs_bottomUp(self, n: int) -> int:
        if n < 3:
            return n
        
        dp = [-1] * (n + 1)
        dp[1] = 1
        dp[2] = 2
         
        for i in range(3, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        
        return dp[n]