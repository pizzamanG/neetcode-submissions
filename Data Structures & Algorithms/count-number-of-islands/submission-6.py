class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:




        def search(cell):

            i, j = cell

            if grid[i][j] !='1':
                return 


            elif grid[i][j] =='1':
                grid[i][j] = '#'

                moves = [(i-1,j), (i+1,j),(i,j-1),(i,j+1)]

                for move in moves:
                    new_i, new_j = move
                    if 0 <= new_i < len(grid) and (0 <= new_j < len(grid[0])):
                        search((new_i, new_j))
        

        count = 0 

        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == '1':
                    count +=1
                    search((i,j))
        
        return count




        