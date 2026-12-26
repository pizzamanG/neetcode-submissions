class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:


        row = defaultdict(lambda : set())
        col =defaultdict(lambda :set())
        grid = defaultdict(lambda :set())

        for i in range(len(board)):
            for j in range(len(board[0])):

           
                g = (i // 3, j //3)

                num = board[i][j]
                if num == '.':
                    continue 
                if num in row[i] or num in col[j] or num in grid[g]:
                    return False
                
                row[i].add(num)
                col[j].add(num)
                grid[g].add(num)
   
        
        return True
        