class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []
        
        def dfs(i, cur, total):
            # Base-case 1
            if total == target:
                res.append(cur.copy())
                return
            
            # Base-case 2
            if i >= len(nums) or total > target:
                return
            
            # Decision to Include nums[i] 
            cur.append(nums[i])
            dfs(i, cur, total + nums[i]) # not i + 1 because we can repeat
            cur.pop() # Clean-up

            # Decide not to include nums[i]
            dfs(i + 1, cur, total)
        
        # Call dfs with start index = 0, empty cur and total = 0
        dfs(0, [], 0)
        return res
