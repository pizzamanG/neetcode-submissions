class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        from collections import deque



        def search(r,c):
           


            q = deque([(r, c)])
            while q:
                i, j = q.popleft()
               



                directions = [(i+1, j), (i-1,j), (i,j+1), (i, j-1)]
             
                for cell in directions:
                    i, j = cell

                    if 0<= i < len(grid) and 0 <= j <len(grid[0]):
                        if grid[i][j] == '1':
                            grid[i][j] = '#'
                            q.append([i,j])
        

        islands = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] != '1':
                    continue

                elif grid[i][j] == '1':
                    islands +=1
                    search(i,j)
        
        return islands





        