class Solution:
    def combine(self, n: int, k: int) -> List[List[int]]:
        combs, curComb = [], []
        self.helper(1, curComb, combs, n, k)
        return combs
    
    def helper(self, i, curComb, combs, n, k):
        #Base case
        if len(curComb) == k:
            combs.append(curComb.copy())
            return
        
        #base case 2
        if i > n:
            return

        # Decide to include i
        curComb.append(i)
        self.helper(i + 1, curComb, combs, n, k)
        curComb.pop()

        # Decide to not include i
        self.helper(i + 1, curComb, combs, n, k)


