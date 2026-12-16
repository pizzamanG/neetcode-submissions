class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        total = (n * n+1) // n


        count = n


        for i in nums:
            count ^= i
        
        for i in range(n):
            count ^= i

        
        return count


        
        