class Solution:
    def countSubstrings(self, s: str) -> int:
        n = len(s)
        countSubstrings = 0

        # dp[i][j] stores whether substring s[i...j] is a plaindrome or not ?
        dp = [[False] * n for _ in range(n)]

        # count only when a new cell contributing to a palindrome, only on base-casea and so inside two for loops
        for i in range(n):
            dp[i][i] = True # A single character is a palindrome
            countSubstrings += 1
        
        for start in range(n - 1, -1, -1): # reverse loop
            for end in range(start + 1, n): # forward loop starting with start + 1
                if s[start] == s[end]:
                    if end - start == 1 or dp[start + 1][end -1]:
                        dp[start][end] = True
                        countSubstrings += 1
        
        return countSubstrings


