class Solution:
    def trap(self, height: List[int]) -> int:
        total = 0
        l_arr = []

        best = height[0]
        for i in range(len(height)):
            best = max(best, height[i])
            l_arr.append(best)
        
        r_arr = []
        best = height[-1]
        for i in range(len(height)-1,-1, -1):
            best = max(best, height[i])
            r_arr.append(best)

        r_arr = r_arr[::-1]
        # print(r_arr)
        for i in range(1,len(height)-1):

            h = height[i]
            l = l_arr[i-1]
            r = r_arr[i+1]

            area = min(l, r) - h
            if area > 0:
                total +=area
            # print(area, height[i], i, l, r)
        
        return total








