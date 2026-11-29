class Solution:
    def missingNumber(self, nums: List[int]) -> int:

        nums = sorted(nums)

        start = -1

        for i in nums:
            if i != (start+1):
                return (start+1)
            start +=1

        if nums[-1] != start +1:
            return start +1


