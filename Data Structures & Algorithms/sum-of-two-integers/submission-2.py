class Solution:
    def getSum(self, a: int, b: int) -> int:
        
        
        power = 0
        carry = 0
        exp = 2**power
        answer = 0 
        while power <32:
            a_digit = (a&exp) >> power
            b_digit = (b&exp) >> power

            action = (carry ^ a_digit ^ b_digit)

            


            if action ==1:
                answer |= exp

            carry = (a_digit & b_digit) | (a_digit & carry) | (b_digit & carry)
            power +=1
            exp = 2**power


        if answer & (1 << 31):
            answer = ~(answer ^ 0xFFFFFFFF)

        return answer



        