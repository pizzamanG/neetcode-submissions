class Solution:
    def characterReplacement(self, s: str, k: int) -> int:


        l = 0
        r = 0

        from collections import Counter

        chars = Counter()
        best = 0 

        while l<=r and r < len(s):

            char = s[r]
            chars[char] +=1

            common_letter, most_frequent = chars.most_common(1)[0]
            replacements = ( (r-l)  + 1 )  - most_frequent

            # print(common_letter, most_frequent, replacements, l, r)
           
            if replacements <=k:
                best = max(best, (r-l) + 1)



            while (replacements > k) and l <r:
                
                l_char = s[l]
                chars[l_char] -=1
                l +=1
                common_letter, most_frequent = chars.most_common(1)[0]
                replacements = ( (r-l)  + 1 )  - most_frequent
               

               
            # print(l,r, "H")
            r +=1
        
    
        return best





        