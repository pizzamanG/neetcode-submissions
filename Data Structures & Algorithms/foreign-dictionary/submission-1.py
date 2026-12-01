
class Solution:
    def foreignDictionary(self, words: List[str]) -> str:

        dic = {c: set() for word in words for c in word}
        edges = []

        for i in range(len(words)-1):
            a= words[i]
            b = words[i+1]

            if len(a) > len(b) and a.startswith(b):
                return ""

           

            max_iter = min(len(a), len(b))
            for char in range(max_iter):
                if a[char] != b[char]:
                    dic.setdefault(a[char], set()).add(b[char])
                    break
  
        visited = set() 
        completed = ""



        def cycle_detection(node):
            nonlocal completed
            if node in visited:
                return False
            visited.add(node)

            for nei in dic[node]:
                res = cycle_detection(nei)

                if res == False:
                    return False

            
            visited.remove(node)
            if node not in completed:
                completed +=node
            return node
        

      
        for char in dic.keys():
            res = cycle_detection(char)
            if res == False:
                return ""
        
        return completed[::-1]
        



        
      

        
            
            
            
            
            

            








        #initialise a dictionary
        #word - 


        
        