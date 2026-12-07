class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        dic = {}
        
        for s in strs:
            leader = tuple(sorted(s))
            dic.setdefault(leader, []).append(s)
            
          
               

           

        
        return (list(dic.values()))


        