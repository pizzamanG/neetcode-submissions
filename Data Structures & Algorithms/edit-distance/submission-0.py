class Solution:
    def minDistance(self, word1: str, word2: str) -> int:

        #same length.  it's number of differing chars
        #one longer than the other.

        memo = {}
        def solver(i, j):
            
            
            if i == len(word1):
                memo[(i,j)] = len(word2) - j
            
            if j == len(word2):
                memo[(i,j)] = len(word1) - i

            if (i,j) in memo:
                return memo[(i,j)]

            
 


            #if chars match advance pointers.
            

            #options - delete one character
            # insert a character
            #replace.

            #repalace would be 1 + (i+1, j+1)
            #delete would be 1+ (i+1, j)
            #insrer would be 1+(i, j+1)

            if word1[i] == word2[j]:

                res = solver(i+1, j+1)

            else:
                res = min( 1+ solver(i, j+1),  1+solver(i+1, j), 1+ solver(i+1,j+1))
                
            
            memo[(i,j)] =  res
            return res
        
        return solver(0,0)
            



        
  
        




        
        