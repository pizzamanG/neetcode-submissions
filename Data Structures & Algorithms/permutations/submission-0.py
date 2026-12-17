class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        out = []

        def finder(p):

            if len(p) == len(nums):
                out.append(p)
           
            for i in nums:
                if i not in p:
                    finder(p + [i])

                
        

        finder([])
        return(out)
            




     
        

       

        