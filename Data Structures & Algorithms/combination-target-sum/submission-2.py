class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        results = []

        def finder(target, start, path):

            if target < 0:
                return
            
            if target ==0:
                results.append(path.copy())

                return
            

            for i in range(start, len(nums)):
                digit = nums[i]
                path.append(digit)
                finder(target-digit, i, path)

                path.pop()


            

        finder(target, 0, [])
        return results


            
                
                
                

                    
                





        