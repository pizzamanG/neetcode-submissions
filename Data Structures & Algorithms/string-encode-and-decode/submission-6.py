class Solution:

    def encode(self, strs: List[str]) -> str:
        out = ""

        for s in strs:
            l = str(len(s))
            out += l
            out += '#'
            out += s

        return out

    def decode(self, s: str) -> List[str]:
        i = 0
        out = []
        while i < len(s):
            length = ''
            char = s[i]

            while s[i] != '#':
               
                length +=  s[i]
                i +=1
            
            i+=1
           

            length = int(length)
            end = (i + length)
            new_string = ''

           
            while i < end:
                new_string += s[i]
                i+=1
            out.append(new_string)
        
        return out
      
            




