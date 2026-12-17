class Solution:
    def partitionLabels(self, s: str) -> List[int]:
        indices = {}
        for i, c in enumerate(s):
            indices[c] = i

   

        i = 0
        out = []
        while i < len(s):

            char = s[i]
            
          
            start = i
            end = indices[s[i]]


            while i  < end:
                new_char = s[i]
                end = max(end, indices[new_char])
                
                i +=1
   
            
            out.append(s[start:end+1])

            i  = end +1
        return [len(i) for i in out]
        














        


        