class Solution:
    def reverseBits(self, n: int) -> int:

        power = 0
        result = 0 
        while (power) < 32:
            print(power)

            digit = (n & (2**power)) >> power
            result += digit << (31 - power)
            power +=1
        
        return result


        