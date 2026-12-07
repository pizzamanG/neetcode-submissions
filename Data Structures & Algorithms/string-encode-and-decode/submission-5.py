class Solution:
    def encode(self, strs: List[str]) -> str:
        message = ""

        for s in strs:
            length = len(s)
            length_prefix = str(length)
            string_prefix = length_prefix + '#'
            encoded = string_prefix + s
            message += encoded

        return message

    def decode(self, s: str) -> List[str]:
        out = []
        length_bit = ''
        

        i = 0
      

        while i < len(s):
            char = s[i]
            
            while char != '#':
                
                
                length_bit += char
                i += 1
                char = s[i]

           
            message = ''
            i +=1
            length_bit = int(length_bit) + (i)
            while i < length_bit:
                message += s[i]
                i +=1
                
       
            out.append(message)

            
       
            length_bit = ''

        return out