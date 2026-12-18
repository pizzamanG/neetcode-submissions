class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        from collections import deque 

        q = deque()

        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 0:
                    q.append([r,c,1])
        
        visited = set()
        while q:

            node = q.popleft()
            i, j, dist = node

            moves = [(i+1,j), (i-1,j),(i,j+1),(i,j-1)]

            for move in moves:
 
                i_new, j_new = move

                if 0 <= i_new < len(grid) and  0 <= j_new < len(grid[0]):

                    if (i_new, j_new) not in visited:
                        visited.add((i_new,j_new))

                        if grid[i_new][j_new] >= 1:
                            grid[i_new][j_new] = dist
                            q.append([ i_new, j_new,dist+1])











        