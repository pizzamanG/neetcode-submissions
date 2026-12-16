class Solution:
    def climbStairs(self, n: int) -> int:


        prev2 = 0
        prev= 1
        for i in range(1,n+1):

            curr = prev2 +prev
            prev2 = prev
            prev = curr
        
        return curr
        