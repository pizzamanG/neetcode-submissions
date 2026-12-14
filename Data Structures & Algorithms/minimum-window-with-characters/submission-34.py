class Solution:
    def minWindow(self, s: str, t: str) -> str:
        from collections import Counter 
        target_freq = Counter(t)
        freq = Counter()

        l = 0 
        r = 0 
        matched = 0
        best = float('inf')
        best_indices = []

        while l<=r and r<len(s):
            char = s[r]
            if char in target_freq:
                freq[char] +=1
                if freq[char] == target_freq[char]:
                    matched +=1



            while matched == len(target_freq):
                
                if (r-l +1) <= best:
                    best = (r-l +1)
                    best_indices = [l,r]
                   
                   

                l_char = s[l]
               
                if l_char in target_freq:
                    freq[l_char] -=1
                    if freq[l_char] < target_freq[l_char]:
                        matched -=1
                l +=1
            
            

            r +=1
          
        if best == float('inf'):
            return ""
        l, r = best_indices
        return s[l:r+1]



        