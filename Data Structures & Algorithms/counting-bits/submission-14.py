class Solution:
    def countBits(self, n: int) -> List[int]:

        power = 0
        arr=[0] * (n+1)
        start = 1
        while start <= n:


            if start == (2**power):
                arr[start] =1
                power +=1
      
            else:

                remaining =  start - (2**(power-1))
                arr[start] = arr[remaining] + arr[2**(power-1)]
            start +=1
        
        return arr










        


        