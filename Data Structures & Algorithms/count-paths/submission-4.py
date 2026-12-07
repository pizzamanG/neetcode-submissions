class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        memo = {}




        def find(r, c):

            if r == (m-1) and c == (n-1):
                return 1
            
            if (r, c) in memo:
                return memo[(r,c)]
            
            else:
                moves = [(r+1,c), (r,c+1)]
                subtotal = 0
                for move in moves:
                    r_new, c_new = move
                    if (0 <= r_new < m) and (0 <= c_new < n):
                        subtotal += find(r_new, c_new)
                
                memo[(r,c)] = subtotal

                return memo[(r,c)]
        

        return find(0, 0)



                        
                         