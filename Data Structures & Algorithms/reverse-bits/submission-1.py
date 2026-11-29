class Solution:


    def reverseBits(self, n: int) -> int:
        bits = 0 
        power =0 
        exp = 2**power

        while power <= 31:

            bit = ((n&exp) >> power) << (31-power)
            print(31-power, power)
            bits += bit
            power +=1
            exp = 2** power
        
        return bits
        