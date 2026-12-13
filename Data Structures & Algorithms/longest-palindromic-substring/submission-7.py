class Solution:
    def longestPalindrome(self, s: str) -> str:
        best = 0 
        best_arr = []
        for i in range(len(s)):

            for l, r in [(i,i),(i,i+1)]:

           

            

                while (l>=0) and (r<len(s)) and s[l] == s[r]:
                
                    if  ((r-l) + 1) > best:
                    
                        best = (r-l)+1 
                        best_arr =[l,r]
                        print(best,best_arr, l, r)
                        

                            
                          
                        
                    l -=1
                    r+=1
                


        l, r= best_arr
        return s[l:r+1]


            
            

            
        