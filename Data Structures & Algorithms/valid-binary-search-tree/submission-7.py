# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        def dfs(node, lower, upper):
            if node is None:
                return True

            if not (lower < node.val < upper):
                return False

            res_left = dfs(node.left, lower, node.val)
            res_right = dfs(node.right, node.val, upper)

            return res_left and res_right

        return dfs(root, -float('inf'), float('inf'))

                


                
                



             

                
                


        


