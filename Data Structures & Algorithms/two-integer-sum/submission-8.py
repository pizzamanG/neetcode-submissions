class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        comp = {}

        for i in range(len(nums)):
            if nums[i] not in comp:
                comp[nums[i]] = i
           
            rem = target - nums[i]
            if rem in comp and comp[rem] != i:
                return sorted([i, comp[rem]])

            
        