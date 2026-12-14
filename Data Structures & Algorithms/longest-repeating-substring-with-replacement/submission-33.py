class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        from collections import Counter

        freq = Counter()
        l = 0 
        r = 0
        best = 0
        while (l<=r) and r < len(s):



            freq[s[r]] +=1
            common_char, common_count = freq.most_common()[0]
            total_swaps = ((r-l) + 1 ) - common_count
            
            while total_swaps > k:
                freq[s[l]] -=1
                l +=1
                common_count = freq.most_common(1)[0][1]
                total_swaps = (r - l + 1) - common_count
            
            best=  max(best, (r -l) +1)

            r +=1
                    
              
          

        
        return best






        #for a window. the number of swaps, is the window length - most common character freq
        #we grow the window until we hit K. record it. THen shrink from the left.
        




        