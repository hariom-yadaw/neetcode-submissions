class Solution:
    # Count only when the new character/cell contributes in making a substring palindrome
    def countSubstrings(self, s: str) -> int:
        n = len(s)

        #dp[i][j] stores whether a substring s[i...j] is a palindrome or not ?
        dp = [[False] * n for _ in range(n)]
        countSubstrings = 0

        # Base-case: every substring of 1 length is a palindrome
        for i in range(n):
            dp[i][i] = True
            countSubstrings += 1
        
        for start in range(n - 1, -1, -1):              # 1st loop in Palindromic DP: Reverse loop
            for end in range(start + 1, n):           # 2nd loop in Palindromic DP: Forward loop

                if s[start] == s[end]:
                    # either its a two length substring or the remaing interior is also a palindrome
                    if end - start == 1 or dp[start + 1][end - 1]:
                        dp[start][end] = True
                        countSubstrings += 1
        
        return countSubstrings


