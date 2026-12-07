class Solution:
    def isValid(self, s: str) -> bool:

        stack = []

        mappings = {"}":"{" , ")":"(", "]":"["}
        for i in s:
            if i in '({[':
                stack.append(i)
            
            else:
                if not stack:
                    return False

                b = stack.pop()
                if mappings[i] != b:
                    return False
        
        if stack:
            return False
        
        return True


        