class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        adj = {}

        def finder(node, target):
            if node in visited:
                return False
            
            visited.add(node)

            if node == target:
                return True
            
            if node not in adj:
                return False
            for nei in adj[node]:
                res = finder(nei, target)
                if res == True:
                    return True
            return False
                


        for i, j in edges:

            visited = set()

            if finder(i,j):
                return [i,j]

            adj.setdefault(i, []).append(j)
            adj.setdefault(j, []).append(i)


     

      
          
                


        
        

            
            
        