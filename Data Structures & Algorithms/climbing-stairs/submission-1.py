class Solution:
    def climbStairs(self, n: int) -> int:

        if n <2:
            return 1

        prev2 = 0
        prev = 1
        curr = 0

        for i in range(n):
            curr = prev + prev2
            prev2 = prev
            prev = curr
            print(curr)
        return curr
        