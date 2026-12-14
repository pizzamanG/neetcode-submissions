class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        dic = {}
        for s in strs:
            canonical = tuple((sorted(s)))
            
            dic.setdefault(canonical, []).append(s)
        
        out = []
        for k in dic.keys():
            out.append(list(dic[k]))
        
        return out
        