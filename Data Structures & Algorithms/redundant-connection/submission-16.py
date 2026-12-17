class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        adj = {}

        for i, j in edges:
            adj.setdefault(i, []).append(j)
            adj.setdefault(j, []).append(i)


        def finder(node):
            nonlocal edge
            if node not in visited:
                visited.add(node)

                for nei in adj[node]:
                    if sorted([node,nei]) != edge:
                        res = finder(nei)
            
            if node in visited:
                return
        
            
        can = []
        skip = {}
        for edge in reversed(edges):
            visited = set()
            finder(next(iter(adj)) )

            if len(visited) == len(adj):
                return edge

          
                


        
        

            
            
        