class Solution:

    def maxSubArray(self, nums: List[int]) -> int:
        # cases: simple add
        # cases - new element is larger than everything we have so far.
        # new element shrinks us - but allows us to grab a better element later.
        # new element is less than everything so far. we restart from the next oen 
   
     
        current = nums[0]
        l = 0
        r = 0
        best = nums[0]

        for i in nums[1:]:
            if current < 0:
                current = i
                
            elif current >=0:
              
             
                current += i
             
            best = max(best, current)

        
        
        return best
                



       



        
            









        