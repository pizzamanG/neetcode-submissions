class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:

        from collections import deque

        q = deque()

        
        fruit_count = 0 

        for i in range(len(grid)):
            for j in range(len(grid[0])):
                if grid[i][j] == 2:
                    q.append([i,j,0])
                elif grid[i][j] ==1:
                    fruit_count +=1

        
        visited = set()
        time = 0
        while q:

            i,j, time = q.popleft()
         

            moves = [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]

            for move in moves:
                new_i, new_j = move

                if 0 <= new_i < len(grid) and 0 <= new_j <len(grid[0]):
                    if (new_i, new_j) not in visited:
                        if grid[new_i][new_j] == 1:
                            fruit_count -=1
                            visited.add((new_i,new_j))
                            q.append([new_i, new_j, time +1])
        
        
 
        if fruit_count != 0:
            return -1
        return time 

        