class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # Rules
            # 1. Only add open parenthesis if OPEN < n
            # 2. only add a closing parenthesis if CLOSE < OPEN
            # 3. Valid if and only if OPEN = CLOSED = N
        
        stack = []
        res = []

        def backtrack(openCount, closeCount):
            # Base-case
            if openCount == closeCount == n:
                res.append("".join(stack))
                return
            
            if openCount < n:
                stack.append("(")
                backtrack(openCount + 1, closeCount)
                stack.pop()
            
            if closeCount < openCount:
                stack.append(")")
                backtrack(openCount, closeCount + 1)
                stack.pop() 
        
        backtrack(0, 0)
        return res