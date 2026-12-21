class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:


        #path with the minimum maximum element in it
        #maybe we do dijkstra - that gives the total path.

        #if we start at the end and propagate backwards - 
        #a similar problem is number of paths. instead of returning that,
        #perhaps we return the min of the maxes.

        import heapq

        i = 0 
        j = 0
        start = grid[i][j]
        q = [(start, i, j )]
        heapq.heapify(q)
        visited = {(0,0)}

        maximum = start

        while q:
            val, i, j = heapq.heappop(q)
            maximum = max(val, maximum)

            if i == len(grid) - 1 and j == len(grid[0]) - 1:
                return maximum
            moves = [(i+1, j),(i-1,j), (i, j-1), (i, j+1)]
            for x, y in moves:
                if 0 <= x < len(grid) and 0 <= y < len(grid[0]) and (x,y) not in visited:
                    visited.add((x,y))
                    heapq.heappush(q, (grid[x][y], x, y))
                        
       

               