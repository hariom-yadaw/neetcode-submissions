class Solution:
    def solveNQueens(self, n: int) -> List[List[str]]:
        # Rules: We'll start putting each queen in separate rows.
        # To make sure they don't attack each other,  
            # 1. We will
        col = set()
        positiveDiagonal = set()
        negativeDiagonal = set()

        res = []
        board = [["."] * n for _ in range(n)]

        def backtrack(r):
            if r == n: # queen has been put in all rows
                copyRow = ["".join(row) for row in board]
                res.append(copyRow)
                return
            
            for c in range(n):
                if c in col or (r + c) in positiveDiagonal or (r - c) in negativeDiagonal:
                    continue

                # Choose
                col.add(c)
                positiveDiagonal.add(r + c)
                negativeDiagonal.add(r - c)
                board[r][c] = "Q"

                # Explore
                backtrack(r + 1)

                # Un-do/Backtrack
                col.remove(c)
                positiveDiagonal.remove(r + c)
                negativeDiagonal.remove(r - c)
                board[r][c] = "."
            
        backtrack(0) # start with 1st row '0'
        return res