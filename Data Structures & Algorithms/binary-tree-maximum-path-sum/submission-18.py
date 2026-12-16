# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:

        best = -float('inf')

        def path(node):
            nonlocal best
            if node is None:
                return -float('inf')

            
            left =path(node.left)
            right = path(node.right)
            
           
            best = max(best, left+node.val+right, left, right, node.val, left+node.val, right+node.val)
            t=  max(left+ node.val, right+node.val, node.val)
            print(t)
            return t
        
        path(root)

        return best

            

        