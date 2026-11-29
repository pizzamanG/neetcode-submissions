class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:

        arr = [1] * len(nums)

        for i in range(len(nums)):
            for j in range(i+1, len(nums)):
                if nums[i] < nums[j]:
                    arr[j] = max(arr[j], arr[i] + 1)
        
        return max(arr)



        


   