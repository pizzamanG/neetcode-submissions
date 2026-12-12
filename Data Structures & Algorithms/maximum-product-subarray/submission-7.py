class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        curr_max = nums[0]
        curr_min = nums[0]
        result = nums[0]

     
        for i in range(1,len(nums)):
            n = nums[i]
            a = curr_max * n
            b = curr_min * n 

            curr_max = max(n, a, b )
            curr_min = min (n, a, b)

            result = max(result, curr_max)


        return result

           
            




        