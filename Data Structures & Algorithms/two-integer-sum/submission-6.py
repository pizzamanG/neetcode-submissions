class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        dic = {}

        for i in range(len(nums)):

            comp = ( target- nums[i])
           

            if comp in dic:
                return sorted([i, dic[comp]])
            dic[nums[i]] = i
            
        print(comp, dic)
            

       
        