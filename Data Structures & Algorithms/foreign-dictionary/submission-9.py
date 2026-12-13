class Solution:
    def foreignDictionary(self, words: List[str]) -> str:


        out = []
        visited = set()
        visiting = set()
        adj = {c: [] for word in words for c in word}
        for i in range(len(words)-1):
            first = words[i]
            second = words[i+1]


            
            if len(second) < len(first) and first.startswith(second):
                return ""
            

            index = 0

           

            while index < min(len(first), len(second)) and (first[index] == second[index]):
              
                index +=1

            
            if index < min(len(first), len(second)):
                adj[first[index]].append(second[index])









       
        def finder(node):
            

            if node in visiting:
                return False

            if node in visited:
                return True
            visiting.add(node)
        
            
            if node not in visited:
                visited.add(node)
           

            
            for i in adj[node]:
                res = finder(i)
                if not res:
                    return False
            
            

            visiting.remove(node)
            out.append(node)
            return True

        
        for i in adj.keys():
          


            res = finder(i)
            if not res:
                return ''
        
       
        return ''.join(out[::-1])

        





        
            
            
            
    
        

        