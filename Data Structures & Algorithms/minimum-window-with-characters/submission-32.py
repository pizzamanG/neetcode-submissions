class Solution:



    def minWindow(self, s: str, t: str) -> str:
        from collections import Counter
        dic = Counter()
        ref = Counter(t)

         
        best = float('inf')

        best_indices = [0,0]
        l = 0
        r = 0 


        matched = 0

        while (l <= r) and r < len(s):

            while matched < len(ref) and r < len(s):

                letter = s[r]
                dic[letter] +=1
                if dic[letter] == ref[letter]:
                    matched +=1

               
                r +=1
        
            while matched >= len(ref):
               
                letter = s[l]
                dic[letter] -=1

                if dic[letter] < ref[letter]:
                    matched -= 1

                l +=1
              
                if (r-l) < best:
                    best = (r-l)
                    best_indices  = [l-1, r]
                   
        

        return s[best_indices[0]: best_indices[1]]
            

        