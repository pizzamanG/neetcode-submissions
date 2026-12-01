


class Solution:
    def rob(self, nums: List[int]) -> int:

        best = 0 


        #do not rob first house


        prev2 = 0
        prev1 = 0
        for i in range(1,len(nums)):
            total = max(prev2 + nums[i], prev1)
           
            best =max(total, best)
            prev2 = prev1
            prev1 = total

        
        #rob first house 

        prev2 = 0 
        prev1 = nums[0]

        for i in range(1,len(nums)-1):
            total = max(prev2 + nums[i], prev1)
            print(total, prev2, prev1)
            best =max(total, best)
            prev2 = prev1
            prev1 = total

        return max(best, prev1)
            




        
        