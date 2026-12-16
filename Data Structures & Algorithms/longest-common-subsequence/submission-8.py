class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        memo = {}
        def finder(i, j):

            if (i,j) in memo:
                return memo[(i,j)]

            else:

                if (i>= len(text1)) or (j>=len(text2)):
                    memo[(i,j)] = 0
                    return 0

                if text1[i] == text2[j]:
                    res = 1 + + finder(i+1, j+1)
                
                else:

                    res=  max( finder(i+1,j), finder(i, j+1))

            memo[(i,j)] = res
            return res
                


        

        return finder(0,0)

            
        

        