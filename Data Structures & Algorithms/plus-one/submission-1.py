class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

        carry = 0
        i = len(digits) -1
        digits[i] = digits[i] +1
        out = []
       
        while i >= 0:
            

            digits[i] = digits[i] + carry

            if digits[i] >9:
                carry = 1
                digits[i] = 0
            else:
                carry = 0

            
            out.append(digits[i])
            
            i-=1
        
        if carry:
            out.append(1)

        
        return out[::-1]
            
















        