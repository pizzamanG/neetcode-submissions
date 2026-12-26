class Solution:
    def myPow(self, x: float, n: int) -> float:

        def rec(x, n):

            if n ==0:
                return 1

            half = rec (x, abs(n) //2)

            if n % 2  == 0:
                return half * half
            
            else: return  x * half * half

        

        if n < 0:
            return 1 / rec(x,n)
        
        return rec(x,n)































        