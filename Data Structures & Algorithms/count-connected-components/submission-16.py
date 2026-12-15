class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        adj = {i:[] for i in range(n)}

        for i, j in edges:
            adj.setdefault(i, []).append(j)
            adj.setdefault(j, []).append(i)

        
        visited = set()


        def finder(node):
            if node in visited:
                return None
            
            visited.add(node)
            
            for nei in adj[node]:
                if nei not in visited:
                    finder(nei)

                
        count = 0 

        for i in range(n):
            if i not in visited:
                finder(i)
                count +=1
            if len(visited) == n:
                return count
           
        return count




        

        