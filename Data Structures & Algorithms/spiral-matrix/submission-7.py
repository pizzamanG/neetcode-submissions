class Solution:
    def spiralOrder(self, matrix: List[List[int]]) -> List[int]:

        visited = set()
        arr = []


        def move_right(cell):
            r, c = cell
            if (cell not in visited) and c < len(matrix[0]) :
                visited.add(cell)
                arr.append(matrix[r][c])
                return move_right((r, c+1))
            
            else:
                return(r+1, c-1)
           

        def move_down(cell):
            r, c = cell
            if cell not in visited and r < len(matrix):
                visited.add(cell)
                arr.append(matrix[r][c])
                return move_down((r+1, c))
        
             
            else:
                return (r-1, c-1)
           

        def move_left(cell):
            r, c = cell
            if cell not in visited and c >= 0:
                visited.add(cell)
                arr.append(matrix[r][c])
                return move_left((r,c-1))
        
            else:
                return (r-1,c+1)
            
        def move_up(cell):
            r, c = cell
            if cell not in visited and r >=0 :
                visited.add(cell)
                arr.append(matrix[r][c])
                return move_up((r-1, c))
        
                  
            else:
                return (r+1,c+1)
            
        r,c = 0,0
        while len(visited) < (len(matrix) * len(matrix[0])):
            r, c = move_right((r, c))
            r,c = move_down((r, c))
            r,c = move_left((r, c))
            r,c = move_up((r, c))
        
        return arr


            



          





            
           
        