"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:


        nodes = {}



        def dfs(node):


            if node in nodes:
                return nodes[node]
            
            if node is None:
                return


            elif node not in nodes:
                new = Node(node.val)
                nodes[node] = new
                new.neighbors = [dfs(nei) for nei in node.neighbors if node.neighbors is not None]
            
            return new
    
        return dfs(node)

    
         