# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:


        def sameTree(node, subRoot):
            if (node is None) and (subRoot is None):
                return True
            if (node is None) or (subRoot is None):
                return False
            if node.val != subRoot.val:
                return False
            
            left = sameTree(node.left, subRoot.left)
            right = sameTree(node.right, subRoot.right)
            return left and right
        
        def dfs(node):
            if node is None:
                return False
            

            if node.val == subRoot.val:
                if sameTree(node, subRoot):
                    return True
            
            l= dfs(node.left)   
            r= dfs(node.right)
        
    
            return l or r
        return dfs(root)

     


        