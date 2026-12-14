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

            if node in visited:
                return True
            
            if node in visiting:
                return False
            visiting.add(node)

            for nei in adj[node]:
                res = finder(nei)

                if res == False:
                    return False
            
            visiting.remove(node)
            visited.add(node)
            out.append(node)
            return True
        
        for i in adj.keys():
            res = finder(i)
            if res == False:
                return ''
            
        
        return ''.join(out[::-1])
        


            

            

        





        
            
            
            
    
        

        