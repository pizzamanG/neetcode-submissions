class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        best = nums[0]
        mini = nums[0]
        maxi = nums[0]

        for i in nums[1:]:

            best = max(best,mini*i, i, maxi*i)
            
            maxi,mini = max(mini*i, i, maxi*i), min(mini *i, i, maxi*i)
            



   
          
        
        return best


         
  

  



   
        
        return best
        