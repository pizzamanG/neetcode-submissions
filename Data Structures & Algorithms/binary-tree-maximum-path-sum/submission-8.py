# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        best = float('-inf')

        #node has choices -  
         #take left child and right child
        # take left child and parent
        # take right child and parent
        #take nothing
        #take left child only
        #take right child only
        #take parent only


        #on any given node. I can know if its worth taking the children path
        #but idk if it's worth giving one up to take the parent.

        #maybe I can recursively calculate for the children first
        # sum with left.  # sum with right.

        #so for node 20 we have 40. that's a complete path, we can log it
        #and best open path is 30.

        #then we can go up to -15.  
        #we can do 

        def dfs(node):
            nonlocal best

            if node is None:
                return 0

            left = 0
            right = 0

           
             
            left = dfs(node.left)
            right = dfs(node.right)



            path = left + right + node.val


          
            best = max(best, path, node.val,left + node.val,right + node.val, )
   

            return max(left + node.val,right + node.val, node.val)

        dfs(root)
        return best


        
            

        