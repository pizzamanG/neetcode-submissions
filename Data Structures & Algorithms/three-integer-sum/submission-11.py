class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums = sorted(nums)
        res = set()
        l = 1
        r = len(nums) -1


        for i in range(len(nums)-2):
            fixed = nums[i]

            l = i+1
            r = len(nums) -1

          
            while l < r:
              
                subtotal = nums[l] + nums[r]



                if subtotal + fixed == 0:
                    res.add( tuple(sorted([fixed,nums[l], nums[r]])))
                    l +=1
                    r-=1
                   

                if subtotal + fixed >0:
                    r -=1
                elif subtotal + fixed <0:
                    l +=1

        return [list(i) for i in res]




    