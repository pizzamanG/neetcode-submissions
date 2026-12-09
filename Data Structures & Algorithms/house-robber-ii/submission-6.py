


class Solution:
    def rob(self, nums: List[int]) -> int:

        if len(nums) == 1:
            return nums[0]
        
        best = 0 
        no_rob_first = nums[1:]
        rob_first = nums[:-1]

        print(rob_first, no_rob_first)

        prev2 = 0
        prev = 0

        for house in no_rob_first:
            swag =  max(house + prev2, prev)
            
            prev2 = prev
            prev = swag

            best = max(best, swag)


      

        prev2 = 0
        prev = 0

        for house in rob_first:
            swag =  max(house + prev2, prev)
            
            prev2 = prev
            prev = swag

            best = max(best, swag)
        
        return best


        