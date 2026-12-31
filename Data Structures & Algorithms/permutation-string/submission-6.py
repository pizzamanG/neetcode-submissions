class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        from collections import Counter 
        s1_dic = Counter(s1)
        s2_dic = Counter()
        l = 0 
        r = 0

        while l<=r and r < len(s2):
            char = s2[r]
            s2_dic[char] += 1

            if s2_dic == s1_dic:
                return True

            while s2_dic > s1_dic:
                print("hello", s2_dic,  l, r)
                s2_dic[s2[l]] -= 1
                l+=1
                if s2_dic == s1_dic:
                    return True


            r +=1
        return False
        






        