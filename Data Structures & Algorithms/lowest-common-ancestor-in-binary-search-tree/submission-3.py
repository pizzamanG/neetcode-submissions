# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        #different branches. we found it
        #node = val and left branch, or node = right val and right branch we are good

        target = {p, q}


        def dfs(node):
            nonlocal target
            if node is None:
                return False
            
            if node in target:
                return node

            left = dfs(node.left)
            right = dfs(node.right)

            if left and right:
                return node


            return left or right
        
        return dfs(root)
            
            

        