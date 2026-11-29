class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        memo = {}

        def rec(t1_i, t2_i, score):
            if (t2_i) == len(text2) or (t1_i) == len(text1):
                return 0

            if (t1_i, t2_i) in memo:
                return memo[(t1_i,t2_i)] 
            
            if text1[t1_i] == text2[t2_i]:
              
                
                res =  1 + rec(t1_i+1, t2_i+1, score)
            
            elif text1[t1_i]!= text2[t2_i]:
                left = rec(t1_i +1, t2_i, score)
                right = rec(t1_i, t2_i+1, score)

                res= max(left, right)
            memo[(t1_i, t2_i)] = res
            return res
            


          
        


        return rec(0,0,0)




        