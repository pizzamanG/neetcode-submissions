from functools import cache

class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        @cache
        def recursive(s_index, p_index):
            if p_index == len(p):
                return s_index == len(s)



            match = s_index < len(s) and (
    s[s_index] == p[p_index] or p[p_index] == '.'
)

            
            if p_index+1 < len(p) and p[p_index+1] == '*':
                return recursive(s_index, p_index +2) or   (match and recursive(s_index+1, p_index) ) 

            return match and recursive(s_index+1, p_index+1)


        return recursive(0, 0)