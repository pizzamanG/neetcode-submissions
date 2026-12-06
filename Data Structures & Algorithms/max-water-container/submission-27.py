class Solution:
    def maxArea(self, heights: List[int]) -> int:


        l = 0
        r= len(heights) -1
        best = 0 





        while (l <r) and r < len(heights):

            l_height = heights[l]
            r_height = heights[r]


            area = (r-l) * min(l_height, r_height)
            best = max(best, area)


            if l_height < r_height:
                l +=1
            
            elif r_height <= l_height:
                r -=1
            
        

        return best 

           

        