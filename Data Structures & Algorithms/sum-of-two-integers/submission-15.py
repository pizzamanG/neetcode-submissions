class Solution:
    def getSum(self, a: int, b: int) -> int:
        power = 0
        carry = 0
        result = 0

        while  power < 32:

            bit = (2**power)
            total = 0

            a_bit = (a&bit) >> power
            b_bit = (b&bit) >> power

            total ^= carry
            total ^= a_bit
            total ^= b_bit
            
            if total ==1:
                result |= (1 << power)
              
            if (a_bit * b_bit):
                carry = 1
            
            elif (a_bit ^ b_bit) and (carry ==1):
                carry = 1
           
            else:
                carry =0
            power +=1

        
        if (result & (2**31)) != 0:

            mask = (2**32) -1
            
            result  = result ^ mask 
            result +=1
            result = -result
        
        return result





           