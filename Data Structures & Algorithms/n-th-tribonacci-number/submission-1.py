class Solution:
    def tribonacci(self, n: int) -> int:
        ti = 0
        ti1 = 1
        ti2 = 1
        if n == 0:
            return ti
        if n == 1:
            return ti1
        if n == 2:
            return ti2
        for i in range(n-2):
            ti3 = ti + ti1 + ti2
            ti = ti1
            ti1 = ti2
            ti2 = ti3
        
        return ti3
