# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        
        pre_iter = iter(preorder)

        dic = {}
        for i in range(len(inorder)):
            dic[inorder[i]] = i


        left_bound = 0
        right_bound = len(inorder) -1

        def dfs(left_bound, right_bound):

            if left_bound > right_bound:
                return None

            node  = next(pre_iter)
            node = TreeNode(node)

            i= dic[node.val]

          
           
       
            node.left = dfs(left_bound,i-1 )
            node.right = dfs( i+1, right_bound)
            
            return node
        
        return dfs(left_bound, right_bound)








#take the node.  look to the left, and to the right in the in order thing.
# If left is empty. put None for that child and return None
#  If it's not empty. take another node from pre order
#if right is empty put None for that child










        
        