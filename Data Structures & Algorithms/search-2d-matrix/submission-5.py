class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:

        #if it's in the row.  binary search in the row
        #

        l = 0 
        r = len(matrix)


        while l < r:

            mid = (l +r) // 2

            if matrix[mid][-1] < target:
                l = mid +1
            
            else:
                r = mid
        
        row = l


        l = 0 
        r = len(matrix[0])

        if row == len(matrix):
            return False

        while (l < r):

            mid = l + (r-l) //2
            if matrix[row][mid] == target:
                return True
            if matrix[row][mid] < target:
                l = mid +1
            else:
                r = mid
        
       

        return False










        