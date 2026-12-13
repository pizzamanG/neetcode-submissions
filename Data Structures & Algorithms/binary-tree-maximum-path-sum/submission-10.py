# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        best = float('-inf')

        #we can either use a node. or we can return the best path that goes through it.
        #at each node - we check the path passing through it, then return the best branch

        def dfs(node):
            nonlocal best
            if not node:
                return 0
            
            else:
                left = dfs(node.left)
                right = dfs(node.right)
            
            node_best = max(node.val + left, node.val +right, node.val)

            best = max(best, node.val + left + right, node_best)
            return node_best
        
        dfs(root)
        return  best


            
            





        