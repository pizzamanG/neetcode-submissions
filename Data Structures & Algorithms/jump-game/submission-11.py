class Solution:
    def canJump(self, nums: List[int]) -> bool:

        best = 0


        for i in range(len(nums)):
            
    
            best = max(best, i + nums[i])
            print(i, best)

            if (i >= best) and i < len(nums)-1:
                return False
        return True

           



        