class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:

        def dfs(cell, index):
            i, j = cell
            char = word[index]

            if cell in visited:
                return False


            if board[i][j] != char:
                return False
            
            if index == len(word) -1:
                return True

            
            
          
            visited.add(cell)

            moves = [ (i+1,j),(i-1,j), (i,j+1),(i,j-1) ]
            for move in moves:
                new_i, new_j = move
                if (0 <= new_i < len(board) )  and (0 <= new_j < len(board[0])):
                    res = dfs(move, index +1)
                    if res == True:
                        return True
            
            visited.remove(cell)
        
        visited = set()
        for i in range(len(board)):
            for j in range(len(board[0])):
                res = dfs((i,j),0)
                if res == True:
                    return True
        return False



        