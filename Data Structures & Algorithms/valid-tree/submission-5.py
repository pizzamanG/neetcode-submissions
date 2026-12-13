class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        visited = set()
        dic = {i:[] for i in range(n)}

        for i, j in edges:
            dic.setdefault(i, []).append(j)
            dic.setdefault(j, []).append(i)


        def search(node, parent):
          
            if node in visited:
                return False
            visited.add(node)
            
            for nei in dic[node]:
              
                
                if nei != parent:
                    res = search(nei, node)

                    if res == False:
                        return False
            return True
        

        if search(0,0) == False:
            return False
        
       
       

     
        if visited != set(dic.keys()):
            return False
        
        return True
        

        