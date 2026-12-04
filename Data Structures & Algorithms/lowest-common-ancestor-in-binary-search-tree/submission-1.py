# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:



        def dfs(node, target):

            if node is None:
                return False
            
            if node == target:
                return True
            
            left = dfs(node.left, target)
            right = dfs(node.right,target)

            return left or right


        
        def finder(root, p ,q):

            if dfs(root.left, p) and dfs(root.left,q):
                res = finder(root.left, p, q)

            elif dfs(root.right,p) and dfs(root.right, q):
                res=finder(root.right, p, q)

            else:
                res = root
            
            return res
        

        return finder(root, p ,q)
            


        







    

        #if the nodes are in different branches. already found the LCA
        # otherwise. keep going in the branch they are in







        