class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        ROWS, COLS = len(board), len(board[0])
        path = set()

        def dfs(r, c, k):
            if k == len(word): # All the required characters matched; before bounds check
                return True

            if (r < 0 or c < 0 or
                r >= ROWS or c >= COLS or
                board[r][c] != word[k] or
                (r, c) in path):
                return False
            
            path.add((r, c))

            res = ( dfs(r + 1, c, k + 1) or
                    dfs(r - 1, c, k + 1) or
                    dfs(r, c + 1, k + 1) or
                    dfs(r, c - 1, k + 1))
            
            # Backtracking
            path.remove((r, c))
            return res
        
        for r in range(ROWS):
            for c in range(COLS):
                if dfs(r, c, 0):
                    return True
        
        return False # Didn't find word

    def exist_2(self, board: List[List[str]], word: str) -> bool:
        for i in range(len(board)):
            for j in range(len(board[0])):
                if self.dfs(board, word, i, j, 0):
                    return True
        
        return False
    
    def dfs(self, board, word, i, j, k):
        if ( i < 0 or  i >= len(board) or j < 0 or j >= len(board[0]) or board[i][j] != word[k]):
            return False
        
        if k == len(word) - 1: # Index of character this cell mauct match; after bounds check
            return True
        
        tmp, board[i][j] = board[i][j], "/"

        res = self.dfs(board, word, i + 1, j, k + 1) or \
              self.dfs(board, word, i - 1, j, k + 1) or \
              self.dfs(board, word, i, j + 1, k + 1) or \
              self.dfs(board, word, i, j - 1, k + 1)
        
        board[i][j] = tmp # Backtracking
        return res
