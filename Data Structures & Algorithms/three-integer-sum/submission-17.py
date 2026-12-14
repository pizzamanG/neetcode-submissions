class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums = sorted(nums)
        trips = set()
        l = 0
        r = len(nums)

        for i in range(len(nums)):
            l = i+1
            r = len(nums) -1

            while (l < r) and r < len(nums):

                subtotal =     (nums[l] + nums[r])  + nums[i]
                
                if subtotal < 0:
                    l +=1
                elif subtotal >0:
                    r -=1
                else:
                    trips.add((nums[i],nums[l],nums[r]))
                    l +=1
                    r -=1
        
        return list(trips)
            


            


        