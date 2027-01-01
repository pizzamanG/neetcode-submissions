from functools import cache
class Solution:
    def findTargetSumWays(self, nums: List[int], target: int) -> int:

       
        memo = {}
        def finder(i, subtotal):
            if (i,subtotal) in memo:
                return memo[(i,subtotal)]

            else:
                if i == len(nums):
                    return int (subtotal == target)
                
                        # print(subtotal, i)
                
                else:
                    res=  (finder(i+1, subtotal + nums[i])+
                    finder(i+1, subtotal - nums[i]) ) 
                    memo[(i,subtotal)] = res
                    return res
        

        return finder(0, 0)

  
            






        