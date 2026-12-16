class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        best = nums[0]

        count = nums[0]
        for i in range(1,len(nums)):

            count = max(nums[i], count + nums[i])
            best = max(best, count)

            
        
        

        return best

        