class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        visited = set()

        adj = {i:[] for i in range(n)}
        for edge in edges:
            a,b = edge
            adj.setdefault(a, []).append(b)
            adj.setdefault(b, []).append(a)

        count = 0


        def dfs(node):
            if node in visited:
                return None
            visited.add(node)
            
            for nei in adj[node]:
                dfs(nei)
            






        for i in range(n):
            if i not in visited:
                count +=1
                dfs(i)
        
        return count


        