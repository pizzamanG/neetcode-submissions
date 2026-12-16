class Solution:
    def hammingWeight(self, n: int) -> int:

        power = 0
        count = 0 
        while  power <= 32:

            digit = ( n &  ( 2**power)  ) >> power
            
            if digit ==1:
                count +=1
            

            power +=1
        
        return count
        
        