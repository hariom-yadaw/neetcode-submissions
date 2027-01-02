class Solution:
    # Count only when the new character/cell contributes in making a substring palindrome

    '''
    Other approaches:
    Recusrion and Memoization:
        Count(i, j) = Count(i + 1, j) 
                        + Count(i, j - 1)
                        - Count(i + 1, j - 1)
                        + (1 if s[i...j] is plaindrome else 0) 
    '''
    def countSubstrings(self, s: str) -> int:
        # Time: O(n^2)
        # Space: O(1)

        n = len(s)
        countSubstrings = 0

        for i in range(n):
            # 1. odd length palindromes
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]: # characters match, new substring found with a new characters
                countSubstrings += 1
                l -= 1
                r += 1
            
            # 2. even lengh palindrome
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]: # characters amcth, new characters found with new characters
                countSubstrings += 1
                l -= 1
                r += 1
        
        return countSubstrings
            

    def countSubstrings_BottomUp(self, s: str) -> int:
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

        # Time: O(n^2)
        # Space: O(n^2)


