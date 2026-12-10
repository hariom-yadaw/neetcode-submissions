class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> List[str]:
        wordSet = set(wordDict) # cheking whether item exist in set => O(1) instead of O(n) in list


        res = [] # final result
        cur = [] # current word
        
        def backtrack(i): # i is the index in string
            if i == len(s):
                res.append(" ".join(cur)) # Cur have all the words now in list, just arramge them in a sentence
                return
            
            for j in range(i, len(s)):
                w = s[i : j + 1] # take a word from index i tp j; j + 1 to include j
                if w in wordDict:
                    cur.append(w) # Choose/Select
                    backtrack(j + 1) # Explore after chhosing 
                    cur.pop() # Un-do/un-select/backtrack
        
        # start fuction with 1st character at index 
        backtrack(0)
        return res