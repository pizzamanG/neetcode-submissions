class Solution:
    def maxArea(self, heights: List[int]) -> int:


        l = 0
        r= len(heights) -1
        best = 0 

        l_height = heights[l]
        r_height = heights[r]




        while (l <r) and r < len(heights):

           

            while (l_height <= r_height) and l < len(heights) and (l <r):
                
             
              
                area = ((r-l)) * min(l_height, r_height)
                best = max(area, best )
                l+=1
                l_height = heights[l]
            
             
                



            while (r_height < l_height) and r>= 0:
              
              
                area = ((r-l) ) * min(l_height, r_height)
                best = max(area, best )
                r -=1
                r_height = heights[r]

        return best

        