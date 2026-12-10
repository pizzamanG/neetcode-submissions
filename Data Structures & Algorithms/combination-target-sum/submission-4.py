class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        memo = {}
        out = []
        def finder(start, amount, matched):

            if amount == 0:
                out.append(matched)
                return 


            for i in range(start, len(nums)):
                subtotal = (amount - nums[i] )
                if subtotal < 0:
                    continue
                else:

                    res = finder(i,subtotal, matched + [nums[i]] )
        finder(0, target, [])
        return out


      
                
                




           
        