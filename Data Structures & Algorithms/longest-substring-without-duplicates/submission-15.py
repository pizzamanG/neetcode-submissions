class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        from collections import Counter 

        freq = set()

        l = 0
        r = 0
        best = 0
        count = 0 

        while l <= r and r <len(s):

            if (s[r] not in freq):
                freq.add(s[r])
                count +=1
                r +=1
                best = max(best, count)
           

            elif r < len(s) and s[r] in freq:
                count -=1
                freq.remove(s[l])
                l +=1
        
        return best





        