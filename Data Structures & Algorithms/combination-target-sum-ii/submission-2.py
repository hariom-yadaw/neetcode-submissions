class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        res = []
        candidates.sort() # No duplcates needed, so sort it so that duplicates are together

        def dfs(i, cur, total):
            # Base case - 1
            if total == target:
                res.append(cur.copy())
                return
            
            # Base case - 2
            if i >= len(candidates) or total > target:
                return
            
            # decision to include nums[i]
            cur.append(candidates[i])
            dfs(i + 1, cur, total + candidates[i])
            cur.pop()

            while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
                i += 1

            # Decision to not include nums[i]
            dfs(i + 1, cur, total)

        # call dfs with start index = 0, empty [] and total = 0
        dfs(0, [], 0)
        return res
