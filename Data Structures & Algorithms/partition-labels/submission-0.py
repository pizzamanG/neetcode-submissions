class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        indices = {}
        for i in range(len(s)):
            if s[i] not in indices:
                indices[s[i]] =[i, i]
            else:
                indices[s[i]][1] = i


        i = 0
        out = []
        while i < len(s):

            char = s[i]
            
            first, end = indices[char]
            start = first


            while first < end:
                new_char = s[first]
                end = max(end, indices[new_char][1])
                
                first +=1
            
            

            if first == end:
                out.append(s[start:end+1])

            i  = end +1
        return [len(i) for i in out]
        














        


        