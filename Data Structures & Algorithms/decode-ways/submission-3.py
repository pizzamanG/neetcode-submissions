class Solution:
    def numDecodings(self, s: str) -> int:
        
        #number 1 or 2 - we can evaluate as a ten
        #if next number is zero - we have to eval cur as a ten
        #if next number is above 6 we eval cur as a unit unless it's 1
        #any nnon zero number can be a zero

        decodings = {0:1}

        for i in range(1,len(s)+1):
            decodings[i] = 0 

            if s[i-1] != "0":
                
                decodings[i] += decodings[i-1]

            # Can I decode the last two characters as a pair?
            if i >= 2 and 10 <= int(s[i-2:i]) <= 26:
                decodings[i] += decodings[i-2]



        return decodings[len(s)]
            

            


