class Solution:
    def isValid(self, s: str) -> bool:
        q = []
        mapping =  {')':'(',  '}':'{', ']':'['}

        for i in s:

            if i  in ')}]' and not q:
                return False
            if i in '([{':
                q.append(i)
            else:
                bracket = q.pop()
                if bracket != mapping[i]:
                    return False
        
        if q:
            return False
        
        return True
        