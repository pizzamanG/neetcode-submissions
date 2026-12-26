"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:

        dic = {}

        def finder(node):
          
            if node in dic:
                return dic[node]
            else:
                n = Node(node.val)
                dic[node] = n

                n.neighbors = [finder(nei) for nei in node.neighbors]
            
            return n

        if not node:
            return None
        finder(node)
        return dic[node]

                

        