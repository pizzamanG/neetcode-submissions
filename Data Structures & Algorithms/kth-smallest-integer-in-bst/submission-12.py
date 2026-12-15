# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        count = 0
        out = None

        def dfs(node):


            nonlocal count
            nonlocal out 



           
            if node is None:
                return
            
            dfs(node.left)
            count +=1

            if count ==k:
                out = node.val
                return None
            dfs(node.right)
        
        
        dfs(root)
        return out
        