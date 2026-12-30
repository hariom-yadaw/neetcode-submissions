class Solution:
    def longestPalindrome(self, s: str) -> str:
        n = len(s)
        bestStart, maxLength = 0, 0 

        for i in range(n):
            # 1. Odd length palindrome
            l, r = i, i
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 > maxLength:
                    maxLength = r - l + 1
                    bestStart = l
                    print(bestStart)
                    print(maxLength)
                l -= 1
                r += 1
            
            # 2. even length palindrome
            l, r = i, i + 1
            while l >= 0 and r < n and s[l] == s[r]:
                if r - l + 1 > maxLength:
                    maxLength = r - l + 1
                    bestStart = l
                    print(bestStart)
                    print(maxLength)
                l -= 1
                r += 1
        
        return s[bestStart : bestStart + maxLength]
                