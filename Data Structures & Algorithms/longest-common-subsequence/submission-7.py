class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        memo = {}
        best = 0


        def search(i, j):
            nonlocal best
            if i >= len(text1) or j >= len(text2):
                return 0
           

            if (i,j) in memo:
                return memo[i,j]

            else:

            
                if text1[i] == text2[j]:
                  
                    res = 1 + search(i+1, j+1)
                    best = max(best, res)
                
                else:
                    left = search(i+1, j)
                    right = search(i, j+1)

                    res = max(left, right)
                memo[(i,j)] = res
                return res
        return search(0,0)
       




      
        