# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:

        #right = increase lower bound
        # left = decrease lower bound

        lower = -float('inf')
        upper = float('inf')


        def dfs(node, lower, upper):

            if not node:
                return True
            if not lower < node.val <upper:
                print(lower, upper, node.val)
                return False
            
        
            
            left = dfs(node.left, lower, node.val)
            right = dfs(node.right, node.val, upper)

            return left and right
        
        return dfs(root, lower, upper)



        