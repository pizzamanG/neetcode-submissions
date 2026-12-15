# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:


        nodes = iter(preorder)

        indices = {}

        for i, v in enumerate(inorder):
            indices[v] = i

        l =0 
        r= len(inorder) -1 
        def dfs(l,r):

            if l > r:
                return None

            node = TreeNode(next(nodes))
            index = indices[node.val]

          
            node.left = dfs(l, index-1)
            node.right = dfs(index+1, r)
            
            return node
        
        return dfs(l, r)






        