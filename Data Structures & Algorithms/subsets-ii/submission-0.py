class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:

        nums = sorted(nums)
        out = []
        def finder(i, arr):

            if i == len(nums):
                out.append(arr)
                return
            

            finder(i+1, arr + [nums[i]])
        

            while i+1 < len(nums) and nums[i+1] == nums[i]:
                i+=1
            finder(i+1, arr)
   

        
        finder(0, [])
        return out

        
        