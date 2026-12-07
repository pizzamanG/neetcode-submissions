# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:


        def finder(node, target):

            if node is None and target is None:
                return True
            
            if node is None or target is None:
                return False
            
            if node.val != target.val:
                return False
            
            if node.val == target.val:
                return finder(node.left, target.left) and finder(node.right, target.right)



        def dfs(node, target):
            if node is None:
                return False
            
            if node.val == target.val:
                if finder(node, target) == True:
                    return True
         
            return dfs(node.left, target) or dfs(node.right, target)
        
        return dfs(root, subRoot)
        