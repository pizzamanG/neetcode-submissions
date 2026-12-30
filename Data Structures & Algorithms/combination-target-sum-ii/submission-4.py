class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates = sorted(candidates)
        memo = {}

        out = set()
        def finder(i, arr):

            

            nonlocal out, candidates
            if sum(arr) == target:
                out.add(tuple(sorted(arr)))
                return

            if sum(arr) > target:
                return
            
            if i >=len(candidates):
                return


            finder(i+1, arr + [candidates[i]])

           
            while i+1 < len(candidates) and candidates[i] == candidates[i+1]:
                i +=1
            
            finder(i+1, arr)

        

        finder(0, [])

        return list(out)
        




        