class Solution:
    def solve(self, board: List[List[str]]) -> None:

        #idea - start from the edges and find all the open regions
        #store them. change them to something

        #then simply iterate the other cells - find 0 regions and change them islands style
        open_set = set()
        end = len(board[0]) -1


        def islands(cell, target, change_to):

            i, j = cell
            if (i, j) in visited:
                return
            
            visited.add((i,j))
            if board[i][j] == target:
                board[i][j] = change_to
              

                for i_new, j_new in [(i+1, j), (i-1,j),(i,j+1),(i, j-1)]:
                    if 0 <= i_new < len(board) and 0 <= j_new < len(board[0]):
                        if board[i_new][j_new] == 'O' and (i_new, j_new) not in visited:
                           
                            islands((i_new,j_new), target, change_to)


        visited = set()
        for i in range(len(board)):
            if board[i][0] == 'O':
                islands((i,0), 'O', '2')
            if board[i][end] == 'O':
                islands((i,end), 'O', '2')

        for i in range(len(board[0])):
            if board[0][i] == 'O':
                islands((0, i), 'O', '2')
           

        last_row = len(board) -1 
        for i in range(len(board[0])):
            if board[last_row][i] == 'O':
                islands((last_row,i), 'O', '2')
               
        
        




        visited = set()
        for i in range(len(board)):
            for j in range(len(board[0])):
                if board[i][j] == 'O':
                    board[i][j] = 'X'
                elif board[i][j] == '2':
                    board[i][j] = 'O'
                    


            
            
        
       
            

            



            
        