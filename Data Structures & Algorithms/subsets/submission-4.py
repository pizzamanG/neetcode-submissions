class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        out = []
        def finder(i, arr):
            if i == len(nums):
                out.append(arr)
                return
            
            finder(i+1, arr + [nums[i]])
            finder(i+1 , arr)

        
        finder(0, [])
        return out



    


        