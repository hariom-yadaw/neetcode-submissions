class Solution:
    def rob(self, nums: List[int]) -> int:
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
        