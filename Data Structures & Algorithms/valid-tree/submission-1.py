class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited = set()
        dic = {i : [] for i in range(n)}
        for i in edges:
            node_in, node_out = i
            dic.setdefault(node_in, []).append(node_out)
            dic.setdefault(node_out, []).append(node_in)




        def dfs(node, prev):
            
            if node in visited:
                return False
            visited.add(node)

            for nei in dic[node]:

                if nei != prev:
                    res = dfs(nei, node)
                    if res == False:
                        return False

            return True
        

        res = dfs(0,None)
      

        if visited != set(range(n)):
            return False
        
        
        return res




        