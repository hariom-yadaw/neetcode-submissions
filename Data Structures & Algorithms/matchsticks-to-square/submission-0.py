class Solution:
    def makesquare(self, matchsticks: List[int]) -> bool:
        totalLength = sum(matchsticks)

        if totalLength % 4 != 0: # 
            return False
        
        length = totalLength // 4 # Integer division
        sides = [0] * 4
        matchsticks.sort(reverse=True) # Catch bigger sides first that do not fit

        def dfs(i):
            # Base-case
            if i == len(matchsticks):
                return True # all sticks has been used successfully and no side overflowed (they are equal)
            
            for side in range(4):
                if sides[side] + matchsticks[i] <= length:
                    sides[side] += matchsticks[i] # Choose
                    if dfs(i + 1):                # Explore
                        return True
                    sides[side] -= matchsticks[i] # un-do/backtrack if dfs(i + 1) = False
            
            return False # No sides satisfy
        
        return dfs(0)
                    