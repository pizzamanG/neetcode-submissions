class Solution:
    def reverse(self, x: int) -> int:

        #we could make an array - each index, right to left is an increasing power of ten
        #flip it as an array. and keep a running total. if we exceed hit the largest legal number and still are not done we are fucke

        str_rep = str(x)

        sign = 1
        if x < 0:
            sign = -1
            str_rep = str_rep[1:]
        arr = []

        result = 0 
        power = 0

        limit = (2**31) -1


        for i in str_rep:
        
            digit = int(i) * (10 ** power)
            room = (limit - result)

            print(i, room, digit, result)

            if digit <= room:
                result += digit
                power +=1
            else:
                return 0
        

        return result * sign






        
        


       
        