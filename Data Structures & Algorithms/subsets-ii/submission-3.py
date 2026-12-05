class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort() # O(N*LogN) which is not going to changen O(N * 2^N)
        subsets, curSet = [], []
        self.helper(0, nums, curSet, subsets)
        return subsets
    
    def helper(self, i, nums, curSet, subsets):
        # base - case
        if i >= len(nums):
            subsets.append(curSet.copy())
            return

        # decision to include nums[i]
        curSet.append(nums[i])
        self.helper(i + 1, nums, curSet, subsets)
        curSet.pop() # Cleanup/un-do the inclusion of nums[i] => Backtracking

        # handle duplicates, skip all duplicate elements before backtracking branch
        while i + 1 < len(nums) and nums[i] == nums[i + 1]:
            i += 1

        # decision NOT to include nums[i] => Backtracking barnch
        self.helper(i + 1, nums, curSet, subsets)