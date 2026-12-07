class Solution:
    def rob(self, nums: List[int]) -> int:

        prev2 = 0
        prev1 = 0
        best = 0 

        for i in nums:
            rob = i + prev2
            dont_rob = prev1
            best = max(rob, dont_rob)

            prev2 = prev1
            prev1 = max(rob,dont_rob)
        
        return best

        