class Solution:
    def hammingWeight(self, n: int) -> int:
        power = 0
        exp = 2**power
        count = 0
        while exp <= n:
            count +=  ( (exp & n) >> power)
            power +=1
            exp = 2**power
        
        return count 


        