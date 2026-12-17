class Solution:
    def jump(self, nums: List[int]) -> int:

        memo = {len(nums)-1: 0}

        def finder(i):
            
            if i >= len(nums) -1:
                return 0

            if i in memo:
                return memo[i]


            jump = nums[i]
            best = float('inf')

            for j in range(i+1, i+nums[i]+1):
                print(i,j)
                best = min(best,  1+ finder(j) )
            

            memo[i] = best
            return best

        return finder(0)





        