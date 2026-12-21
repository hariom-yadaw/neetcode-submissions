class Solution:
    def climbStairs(self, n: int) -> int:
        # Space: O(1) => constant
        if n == 0:
            return 1 # step 0 is where you start and there is exactly one way to be there: no moves   
        if n == 1:
            return 1 # {1}
        if n == 2:
            return 2 # {1, 1}, {2}
        
        n1, n2 = 1, 2
        for i in range(3, n + 1):
            temp = n1 + n2
            n1 = n2
            n2 = temp

        return n2 

    def climbStairs_BottomUp(self, n: int) -> int:
        if n == 0:
            return 1 # we donlt ahve to atke any step and that is one way to climb 0 stairs
        if n == 1:
            return 1 # {1}
        if n == 2:
            return 2 # {1, 1}, {2}
        
        dp = [0] * (n + 1)
        # dp[0] = 1 # we donlt have to take any step and that is only way
        dp[1] = 1 # {1}
        dp[2] = 2 # {1, 1}, {2}

        for i in range(3, n + 1):
            dp[i] = dp[i -1] + dp[i - 2]
        
        return dp[n]