class Solution:
    def rob(self, nums: List[int]) -> int:

        prev2 = 0
        prev = 0

        for i in range(len(nums)):
            curr = max(nums[i]+prev2, prev)
            prev2 = prev
            prev = curr
     

        return curr
        