class Solution:
    def totalNQueens(self, n: int) -> int:
        col = set()
        posDiag = set()
        negDiag = set()

        board = [["."] * n for _ in range(n)]
        count = 0

        def backtrack(r): # put each queen in a separate row
            nonlocal count
            if r == n:
                count += 1
                return
            
            for c in range(n): 
                if (c in col or (r + c) in posDiag or (r - c) in negDiag):
                    continue

                col.add(c)
                posDiag.add(r + c)
                negDiag.add(r - c)
                board[r][c] = "Q"

                # Explore
                backtrack(r + 1)

                # Un-do/Backtrack
                col.remove(c)
                posDiag.remove(r + c)
                negDiag.remove(r - c)
                board[r][c] = "."
        
        backtrack(0) # Start with putting queen in 1st row
        return count