class Solution:
    def tribonacci(self, n: int) -> int:
        t = [0, 1, 1]

        if n < 3:
            return t[n]
        
        for i in range(3, n +1):
            t[i % 3] = sum(t)
        
        return t[n % 3]

    def tribonacci_(self, n: int) -> int:
        if n == 0:
            return 0
        if n == 1:
            return 1
        if n == 2:
            return 1
        
        T0, T1, T2 = 0, 1, 1
        for i in range(3, n +1):
            temp = T0 + T1 + T2
            T0 = T1
            T1 = T2
            T2 = temp
        
        return T2
        