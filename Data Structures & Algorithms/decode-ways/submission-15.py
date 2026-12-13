class Solution:
    def numDecodings(self, s: str) -> int:

        memo = {}

        #a digit can always be a unit
        #it can be a ten if it's under 2, or the character before it is.

        #I think it's recursive. we move a character a time and return the total for the rest


        def search(i):

            if i in memo:
                return memo[i]
            if i == len(s):
                return 1

            if s[i] == '0':
                return 0

            res = search(i +1)
            if  (i+1) < len(s) and 10 <= int(s[i:i+2]) <= 26:
                res += search(i+2)
            memo[i] = res
            return res
            
        
        return search(0)
        

   






        


        


        