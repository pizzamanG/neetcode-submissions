class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        r = 0



        seen = set()
        best = 0 

        while (l <=r) and r < len(s):
      

            while  r < len(s) and (s[r] not in seen):
                seen.add(s[r])
                r +=1
            
            best = max(best, (r-l))
            while r < len(s) and s[r] in seen:
                seen.remove(s[l])
                l +=1
        
        return best



        