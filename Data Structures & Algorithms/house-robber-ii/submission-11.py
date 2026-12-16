class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) ==1:
            return nums[0]



        l =nums[:-1]

        r = nums[1:]
        
        prev2 =0
        prev = 0
        best = 0

        for i in l:
            rob = max(i+prev2, prev)
            best = max(best,rob)
            
            prev2 = prev
            prev =rob
            

        prev2 =0
        prev = 0

        for i in r:
            rob = max(i+prev2, prev)
            best = max(best, rob)
            prev2 = prev
            prev =rob

        
        return best
        



        