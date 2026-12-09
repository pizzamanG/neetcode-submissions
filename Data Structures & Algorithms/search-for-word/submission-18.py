class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        visited = set()

        def dfs(cell, index):
            i,j = cell
            letter = board[i][j]
           
            
            if letter != word[index]:
               
                return False


             
            if (letter == word[index]) and index == len(word) -1:
                return True

            visited.add((i,j))
            moves = [(i+1,j),(i-1,j),(i,j+1),(i,j-1)]

            for move in moves:
                r, c = move
                if (0 <= r < len(board)) and (0 <= c < len(board[0])):
                    if (r,c) not in visited:
                        res = dfs((r, c), index +1)
                        if res == True:
                            return True

            visited.remove((i,j))
            return False
        for i in range(len(board)):
            for j in range(len(board[0])):

                cell = dfs((i, j), 0)
                if cell == True:
                    return True
        return False
        

                

            

            



            
        