class Solution:
    def multiply(self, num1: str, num2: str) -> str:

        mapping = {str(i):i for  i in range(10)}
        position = 0
        outer_power  = 0

        total = 0
        for i in num1[::-1]:
            num1_digit = mapping[i]
            
            power = outer_power
            for j in num2[::-1]:
                subtotal = 1
                num2_digit = mapping[j]

                subtotal *= (num1_digit * num2_digit) * (10 ** power)
                total += subtotal
                power +=1
               
            outer_power +=1
        
        return str(total)

            

                
            





        





        