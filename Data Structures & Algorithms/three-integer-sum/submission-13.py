class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)

        results = set()

        for i in range(len(nums)-2):
            

            fixed = nums[i]
            l = i+1
            r = len(nums) -1 

            while (l <r) and r < len(nums):
                amount  = nums[l] + nums[r]
                total = (amount + fixed)

                if total > 0:
                    r -=1
                elif total <0:
                    l+=1

                if (total ==0):
                
                    results.add(tuple(sorted([fixed, nums[l], nums[r]])))
                    l +=1
                    r -=1
                
        return [list(i) for i in results]
        
        

                
                





        