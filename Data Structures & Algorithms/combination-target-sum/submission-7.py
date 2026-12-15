class Solution:



    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        found = set()
        def finder(index,remaining, arr):

            for i in range(index,len(nums)):

                digit = nums[i]
                new_remaining= remaining - digit

                new = arr + [digit]
        


                if new_remaining <0:
                    continue

           
               
                if new_remaining ==0:
                    found.add(tuple(new))
                
                
                elif new_remaining >0:
                    
                    finder(i, new_remaining, new)
        
        finder(0, target, [])

        return list(found)
                
                


                



            
            

    








        