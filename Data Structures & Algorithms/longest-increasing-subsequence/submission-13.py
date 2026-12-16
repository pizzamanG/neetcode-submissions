class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        memo = {}
        def finder(i):

            if i in memo:
                return memo[i]

            if i == len(nums):
                return 0
            
            best = 1
            for index in range(i+1, len(nums)):
                if nums[index] > nums[i]:
                    best = max(best, 1+ finder(index))
            

            memo[i] = best
            return best


        
        return max( finder(i) for i in range(len(nums)))





 
        


        