class Solution:
    def minCapability(self, nums: List[int], k: int) -> int:
        # IsValid() => Looks for max, a dP implementation
        # Binary Search => Looks for Min

        l, r = min(nums), max(nums)
        res = r

        while l <= r:
            mid = l + (r - l) // 2

            if self.isValid(mid, nums, k):
                res = mid
                r = mid - 1
            else:
                l = mid + 1
        
        return res
    
    def isValid(self, capability, nums, k):
        # DP Implementaion of House Rober with each house 
            # - has a value of 1 if eligible
            # - has a value of 0 is in-eligible
        
        prev2, prev1 = 0, 0

        for num in nums:
            if num <= capability:
                # This house is eligible
                    # Skip : Skip this house and take best from prev1
                    # Incldue : Include this house (wealth = 1) and take best from prev2
                    # Curr = max(skip, include)
                curr = max(prev1, prev2 + 1)
            else:
                # This house is not eligible
                curr = max(prev1, prev2 + 0) # => This is same as curr == prev1 because prev1 >= prev2 always

            prev2 = prev1
            prev1 = curr
        
        return True if prev1 >= k else False
            
 