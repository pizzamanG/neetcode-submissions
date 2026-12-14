class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        left = []
        right = []

        l_total = 1
        r_total = 1

        for i in range(len(nums)):
            l = nums[i]
            r = nums[len(nums)-1 -i]
            l_total *= l
            r_total *= r
            left.append(l_total)
            right.append(r_total)
        
        out = []
        right = right[::-1]
 

        for i in range(len(nums)):
            if i ==0:
           
                l_subtotal = 1
                r_subtotal = right[i+1]
            elif i == len(nums) -1:
                l_subtotal = left[i-1]
                r_subtotal = 1
            else:
                r_subtotal = right[i+1]
                l_subtotal = left[i-1]
                
            # print( l_subtotal * r_subtotal)

 
            out.append(l_subtotal * r_subtotal)
        return out

            
            
        