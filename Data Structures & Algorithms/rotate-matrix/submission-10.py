class Solution:
    def rotate(self, matrix: List[List[int]]) -> None:

        for i in range(len(matrix)):
            for j in range(i,-1,-1):
                matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
        
        
        mid = len(matrix[0]) // 2

        for i in range(len(matrix)):
            for j in range(mid):

                r_col = len(matrix[0])-1 -j

                matrix[i][j], matrix[i][r_col] =  matrix[i][r_col],matrix[i][j]
            

       

        