"""
# Definition for a Node.
class Node:
    def __init__(self, val = 0, neighbors = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        dic = {}
    
        def fix(node):
            if node is None:
                return None
            
            if node not in dic:
                new = Node(node.val)
                dic[node] = new
                if node.neighbors:
                    new.neighbors = [fix(nei) for nei in node.neighbors]
                
              
            
           
            return dic[node]

        fix(node)
        return dic.get(node)
       

     

                
        

        

        



        