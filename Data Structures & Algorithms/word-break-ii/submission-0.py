class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        wordSet = set(wordDict)

        res = [] # final result
        cur = [] # current word
        
        def backtrack(i): # i is the index in string
            if i == len(s):
                res.append(" ".join(cur)) # Cur have all the words now in list, just arramge them in a sentence
                return
            
            for j in range(i, len(s)):
                w = s[i : j + 1] # take a word from index i tp j; j + 1 to include j
                if w in wordDict:
                    cur.append(w) # choose
                    backtrack(j + 1) # Explore
                    cur.pop() # Un-do/backtracking
        
        # start fuction with 1st character at index 
        backtrack(0)
        return res