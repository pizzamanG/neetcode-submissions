class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        #if a number is greater than the number + what we have so far, start new
        

        best = nums[0]
        subtotal = nums[0]
        for i in range(1,len(nums)):

            if ( (subtotal + nums[i]) < nums[i] ):
                subtotal = nums[i]
                best = max(subtotal, best)
                print("F",nums[i], subtotal)
            
            else:
              
                subtotal += nums[i]


            best = max(subtotal, best)
               
            
            
       

        
        return best





        