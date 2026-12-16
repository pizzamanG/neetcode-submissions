class Solution:
    def reverseBits(self, n: int) -> int:
        out = 0
        for i in range(32):

            digit = (n & (2**i) ) >> i

            out |= digit << (31 - i)
        
        return out


        