class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        res = []
        perm = []

        # Store num and frequency in a Hashmap
        count = {n : 0 for n in nums}
        for num in nums:
            count[num] += 1

        def dfs(): # all res, perm and count are accessiblke under this nested function dfs
            # base - case
            if len(perm) == len(nums):
                res.append(perm.copy())
                return

            for n in count:
                if count[n] > 0:
                    perm.append(n)
                    count[n] -= 1

                    dfs()

                    # Backtarcking
                    count[n] += 1
                    perm.pop()
    
        dfs()
        return res