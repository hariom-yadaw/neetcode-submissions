class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return nums[0]
        
        maxRobSkippingFirstHouse = self.robHelper(nums[1:])
        maxRobSkippingLastHouse = self.robHelper(nums[:-1])

        return max(maxRobSkippingFirstHouse, maxRobSkippingLastHouse)

    def robHelper(self, nums: List[int]) -> int:
        rob0, rob1 = 0, 0

        for i in range(len(nums)):
            newRob = max(nums[i] + rob0, rob1) 
            rob0 = rob1
            rob1 = newRob
        
        return rob1
