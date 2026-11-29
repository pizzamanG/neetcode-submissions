class Solution:
    def uniquePaths(self, m: int, n: int) -> int:


        memo = {}



        def search(i,j):
           
            
            if (i,j) in memo:
                return memo[(i,j)]


            if i == (m-1) and j == (n-1):
                memo[(i,j)] = 1
                return 1
            


            down = 0
            right = 0
            if j< (n-1):
                right = search(i, j+1)

            if i < (m-1):
                down = search(i+1, j)
            
            memo[(i,j)] = down + right
            return down + right
        
        search(0,0)

        return memo[(0,0)]
        

         