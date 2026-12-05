# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        counter = 1
        value = None

        def finder(root):
            nonlocal value
            nonlocal counter
            if root is None:
                return None

            
            if value is not None:
                return
            
            finder(root.left)

            val = root.val
           
            if (counter == k):

                
                value = val
               
            counter +=1
                
            

            finder(root.right)
        

        finder(root)
        return value









        