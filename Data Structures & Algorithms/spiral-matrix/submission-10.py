class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        visited = {(0, 0)}  
        arr = [matrix[0][0]]

        r = 0
        c = 0
        i = 0

        moves = [(0,1),(1,0),(0,-1),(-1,0)]
        while len(visited) < ( len(matrix) * len(matrix[0])):\
            
            move = moves[i % 4]
            r_n, c_n = move

            while (r + r_n, c+ c_n) not in visited and (0 <= r + r_n < len(matrix)) and (0 <= c + c_n <len(matrix[0])):
                r, c =  r + r_n, c + c_n
                visited.add((r,c))
                arr.append(matrix[r][c])
    
            i += 1
        
        return arr

            
            








            



          





            
           
        