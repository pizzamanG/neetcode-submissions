# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        count = 1
        value = None

        def dfs(node):
            nonlocal count
            nonlocal value

            if node is None:
                return

            left = dfs(node.left)

           
            if count ==k:
                value = node.val
                
            count +=1
            
            right = dfs(node.right)
        dfs(root)
        return  value

           
            

            

            
                
            

        