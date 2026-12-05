class Solution:
    def minWindow(self, s: str, t: str) -> str:

        from collections import Counter
        count = Counter(t)

        required = len(count)
        formed = 0 

        l = 0
        r = 0
        best = float('inf')
        best_indices = []





        valid = {char:0 for char in t}


     
        
        while (l <= r) and r < len(s):


            while formed != required and r < len(s):
              
                char = s[r]
                if char in t:
                    valid[char] = valid.get(char, 0) +1


                    if valid[char] == count[char]:
                        formed +=1
                r +=1

                # print("L",l, r, valid)
            
            

            while formed == required:

                valid_substring = (r-l)
              
                if valid_substring < best:
                    best = valid_substring
                    best_indices = [l, r]


                l_char = s[l]
                if l_char in t:
                    valid[l_char] -=1

                    if valid[l_char] == count[l_char] -1:
                        formed -=1
                l +=1
                # print("hi",l, r, valid)
            
        if not best_indices:
            return ""
        return s[best_indices[0]:best_indices[1]]


            





          
            
        