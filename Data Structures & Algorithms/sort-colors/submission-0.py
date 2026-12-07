class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        from collections import Counter
        counts = Counter(nums)
        index = 0
        for key in sorted(counts):

            for value in range(counts[key]):
               
                nums[index] =key
                index +=1
        
        return nums