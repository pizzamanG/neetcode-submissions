class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:


        for col in range(len(matrix[0])):
            for row in range(0, col+1):
                matrix[row][col], matrix[col][row] = matrix[col][row] ,matrix[row][col]

        
        for row in range(len(matrix)):
            for col in range(0, len(matrix[0]) // 2):
                col_end = len(matrix[0])-1  - col

                matrix[row][col], matrix[row][col_end]   =  matrix[row][col_end], matrix[row][col],

                
        
      
        