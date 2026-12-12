class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:

        row_zero = 0 in [matrix[0][i] for i in range(len(matrix[0]))]
        col_zero = 0 in [matrix[i][0] for i in range(len(matrix))]

        for i in range(len(matrix)):
            for j in range(len(matrix[0])):
                cell = matrix[i][j]
                if cell == 0:
                    matrix[0][j] = 0
                    matrix[i][0] = 0
        
        for i in range(1,len(matrix[0])):
            cell = matrix[0][i]
            if cell == 0:
                for j in range(len(matrix)):
                    matrix[j][i] = 0
        
        for i in range(1, len(matrix)):
            cell = matrix[i][0]

            if cell ==0:
                for j in range(len(matrix[0])):
                    matrix[i][j] = 0
        

        if row_zero:
            for i in range(len(matrix[0])):
                matrix[0][i] = 0
        
        if col_zero:
            for i in range(len(matrix)):
                matrix[i][0] = 0
        

          
        
        