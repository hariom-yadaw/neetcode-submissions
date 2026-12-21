class Solution:
    def rob(self, nums: list[int]) -> int:
        # Space efficient version
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        
        n1, n2 = nums[0], max(nums[0], nums[1])

        for i in range(3, n + 1):
            temp = max(n2, nums[i -1] + n1)
            n1 = n2
            n2 = temp
        
        return n2

    def rob_bottomUp(self, nums: list[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        if n == 2:
            return max(nums[0], nums[1])
        
        dp = [0] * (n + 1) # to handle index 0
        dp[0] = 0
        dp[1] = nums[0]

        for i in range(2, n + 1):
            dp[i] = max(dp[i - 1], nums[i - 1] + dp[i - 2])
        
        return dp[n]

    def rob_Memoization(self, nums: List[int]) -> int:
        cache = [-1] * (len(nums))
        return self.robMemoRecursive(0, nums, cache)
    
    def robMemoRecursive(self, i, nums, cache):
        # base-case
        if i >= len(nums):
            return 0
        
        if cache[i] != -1:
            return cache[i]
        
        skip = self.robMemoRecursive(i + 1, nums, cache)
        include = nums[i] + self.robMemoRecursive(i + 2, nums, cache)

        cache[i] = max(skip, include)
        return cache[i]
        