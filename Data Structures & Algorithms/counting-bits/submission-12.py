class Solution:
    def countBits(self, n: int) -> List[int]:
   
        memo = {}
        memo[0] = 0

        offset =1
        power =1


       

        for i in range(1, n+1):
            if (i == 2**power):
                power +=1
            memo[i] = 1 + memo[i-(2**(power-1))]
        return [memo[i] for i in range(n+1)]
            

        


            

            






        