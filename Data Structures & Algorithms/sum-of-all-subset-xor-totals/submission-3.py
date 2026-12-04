class Solution:
    def subsetXORSum(self, nums: List[int]) -> int:
        
        def dfs(i, total):
            # Base-case
            if i == len(nums):
                return total
            
            total_include_i = dfs(i + 1, total ^ nums[i]) # include i
            total_notInclude_i = dfs(i + 1, total) # Not include i
            return total_include_i + total_notInclude_i
        
        return dfs(0, 0)