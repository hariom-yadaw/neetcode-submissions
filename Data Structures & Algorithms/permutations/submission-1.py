class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # recursive approach
        return self.helper(0, nums)
    
    def helper(self, i, nums):
        # Base-case
        if i == len(nums):
            return [[]]
        
        res = []
        perms = self.helper(i + 1, nums)

        for p in perms:
            for j in range(len(p) + 1):
                pCopy = p.copy()
                pCopy.insert(j, nums[i]) # Insert nums[i] at j-th index
                res.append(pCopy)
        
        return res