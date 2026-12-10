class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:




        def dfs(cell):
            print(cell)
            r, c = cell
            if grid[r][c] =='0':
                return
            
            if grid[r][c] == '1':
                grid[r][c] = '#'
              
                dirs = [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]
                for new_cell in dirs:
                    new_r, new_c = new_cell

                    if (0 <= new_r < len(grid) ) and (0 <= new_c  < len(grid[0]) ):
                        if grid[new_r][new_c] == '1':
                            dfs((new_r,new_c))
        
        islands = 0 
        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == '1':
                    islands +=1
                    dfs((i,j))
                elif grid[i][j] != '1':
                    continue
        
        return islands
                        
                
        