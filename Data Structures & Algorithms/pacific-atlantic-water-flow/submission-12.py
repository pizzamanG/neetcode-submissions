class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:

        pac = set()
        atl = set()


        def finder(cell, visited):

            if cell in visited:
                return
            
            visited.add(cell)
            i, j = cell

            moves = [(i+1,j),(i-1,j),(i,j+1),(i, j-1)]

            for move in moves:
                new_i, new_j = move

                if ( 0 <= new_i < len(heights)) and (0 <= new_j < len(heights[0])):
                    new_cell = heights[new_i][new_j]

                    if heights[new_i][new_j] >= heights[i][j]:
                        finder((new_i, new_j), visited)


        for i in range(len(heights)):
            for j in range(len(heights[0])):

                pac_row = heights[0][j]
                pac_col = heights[i][0]

                

                finder((0,j), pac)
                finder((i,0), pac)

                last_row = len(heights) -1
                last_col = len(heights[0]) -1

                atl_row = heights[last_row][j]
                atl_col = heights[i][last_col]

                finder((last_row,j), atl)
                finder(    ( i, last_col), atl)
        
        return list(pac & atl)


        