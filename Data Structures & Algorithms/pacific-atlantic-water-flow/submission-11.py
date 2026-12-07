class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        pacific = set()
        atlantic = set()

        def dfs(i, j, ocean):
       
            cell = heights[i][j]
            if (i,j) in ocean:
                return
            if (i, j) not in ocean:
                ocean.add((i, j))
            
            dirs = [(i+1,j), (i-1,j), (i, j+1), (i, j-1)]
            for move in dirs:
                new_i, new_j = move
                if  ( 0 <= new_i < len(heights) ) and (0 <= new_j < len(heights[0])):
                
                   
                    new_cell = heights[new_i][new_j]
                    if new_cell >= cell:
                     
                        dfs(new_i, new_j, ocean)

        for row  in range (len(heights)):
            for col in range(len(heights[0])):
               
                dfs(0, col, pacific)
              
                dfs( row, 0, pacific)
     
               

                dfs( len(heights) -1, col, atlantic)
                dfs(row,  len(heights[0])-1, atlantic)

        return list(pacific & atlantic)



        