class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:
        i = 0 
        j = 0
        count = len(matrix) * len(matrix[0])

        visited = set()
        out = []
        dirs = [(0,1),(1,0),(0,-1),(-1,0)]

        move_step= 0

        while len(visited) < count:

            move = dirs[move_step % 4]
            print(move, i, j )
            while ( 0 <= i < len(matrix)) and (0 <= j < len(matrix[0])) and ((i,j) not in visited):
                visited.add((i,j))
                out.append(matrix[i][j])

                i = i +move[0]
                j = j +move[1]

                print(i,j)
            else:
                i -= move[0]
                j -= move[1]
                move_step += 1
                move = dirs[move_step % 4]
                i += move[0]
                j += move[1]

              




            if move_step>20:
                break
        
        return out

          

        



      
           

            
         







        