class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:

        memo = {}
      

        def finder(number,start):



            if number == 0:
                return [[]]
            if number < 0:
                return []

            

            results = []

            for i in range(start, len(nums)):

                suffixes = finder(number-nums[i], i)

                for s in suffixes:
                    results.append([nums[i]] + s)
            
            memo[(number, start)] = results

            return results
        
        return finder(target, 0 )






            





        

            







     


            
                
                
                

                    
                





        