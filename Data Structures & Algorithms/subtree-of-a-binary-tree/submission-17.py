# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        
        def search(p, q):
            if p is None and q is None:
                return True
            if p is None or q is None:
                return False
            
            if p.val != q.val:
                return False
            
            left = search(p.left, q.left)
            right = search(p.right, q.right)
            return left and right

        def dfs(node, target):
            if node is None:
                return False


            if node.val == target:
                res = search(node, subRoot)
                if res == True:
                    return True
                
        
            left = dfs(node.left,target)

            if left == True:
                return True
            right = dfs(node.right,target)

            if right == True:
                return True

            return False

        
        return dfs(root, subRoot.val)


        