class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0 
        r = 0
        seen = set()
        best = 0
        if len(s) == 0:
            return 0

        while l <=r and r <len(s):
            while r < len(s) and  s[r] not in seen:
                seen.add(s[r])
                best = max(best, (r-l) + 1)
              
                r +=1
          

            while r < len(s)  and  (s[r] in seen):
                we_will_remove = s[l]
                seen.remove(s[l])
             
                l +=1
              
        return best



        