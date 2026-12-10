class Solution:
    def climbStairs(self, n: int) -> int:

        if n ==2:
            return 2
        elif n ==1:
            return 1
      



        total = 0

        
        prev2 = 0
        prev = 1


    
 
        for i in range(n):

            total = (prev + prev2)
            prev2 = prev
            prev = total
   
            print(total, prev, prev2)
            
        
        return prev
        

        


        