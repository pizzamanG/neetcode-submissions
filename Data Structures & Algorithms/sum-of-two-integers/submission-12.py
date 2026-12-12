class Solution:
    def getSum(self, a: int, b: int) -> int:

        carry = 0
        power = 0
        result = 0
        while power <32:

            a_digit =  (a & int((2**power))) >> (power)
            b_digit =  (b & (2**power))  >> (power)
            total = (carry + a_digit + b_digit)

            if (total %2 ) != 0:
                result |=  (2**power)
            
            if total  <2:
                carry = 0
            elif total >=2:
                carry = 1

            power +=1
        

        if result & (1 << 31):
            return ~(result ^ 0xFFFFFFFF)

        return result




            #situations -  carry +1 +1, carry +1, no carry +1, no carry+ 2




        