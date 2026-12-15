class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}

        def finder(i, j): 
            if i == (m-1) and j == (n-1):
                return 1
            
            if (i,j) in memo:
                return memo[(i,j)]
            
            moves = [(i+1,j) , (i, j+1)]


            subtotal = 0
            for move in moves:
                new_r, new_c = move

                if (0 <= new_r < m) and (0 <= new_c < n):
                    subtotal += finder(new_r, new_c)
            

            memo[(i,j)] = subtotal

            return subtotal

        
        return finder(0,0)

        