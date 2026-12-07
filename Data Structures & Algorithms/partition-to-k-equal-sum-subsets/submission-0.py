class Solution:
    def canPartitionKSubsets(self, nums: List[int], k: int) -> bool:
        totalSum = sum(nums)
        if totalSum % k != 0:
            return False
        
        target = totalSum // k
        nums.sort(reverse = True)
        eachSums = [0] * k

        def dfs(i):
            #Base-case
            if i == len(nums):
                return True
            
            for j in range(k):
                if eachSums[j] + nums[i] <= target:
                    eachSums[j] += nums[i] # Choose
                    if dfs(i + 1):         # Explore
                        return True
                    eachSums[j] -= nums[i] # Un-do/Backtracking
                
                if eachSums[j] == 0:
                    break
            
            return False
        
        return dfs(0)