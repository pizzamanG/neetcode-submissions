# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

        nodes = {p, q}
        def finder(node):

            if node is None:
                return False

            if node is p or node is q:
                return node

            left = finder(node.left)
            right = finder(node.right)

            if left is not False and right is not False:
                return node

            if left is False:
                return right
            
            if right is False:
                return left
  
            return False

        
        return finder(root)
            
           
           




        