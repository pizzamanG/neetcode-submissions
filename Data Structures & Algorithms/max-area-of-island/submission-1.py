class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:


        from collections import deque

        q = deque()

        best = 0
        for i in range(len(grid)):
            for j in range(len(grid[0])):

                if grid[i][j] == 1:
                    grid[i][j] = 2
                    area = 1
                    q.append([i,j])

                    while q:
                        i, j = q.popleft()
                        moves = [(i+1,j),(i-1,j),(i, j-1),(i,j+1)]
                        for new_i, new_j in moves:
                            if 0 <= new_i < len(grid) and 0<=new_j <len(grid[0]):
                                if grid[new_i][new_j] == 1:
                                    area +=1
                                    grid[new_i][new_j] = 2
                                    q.append([new_i,new_j])
                    best = max(best, area)

        return best
                        
                    
        