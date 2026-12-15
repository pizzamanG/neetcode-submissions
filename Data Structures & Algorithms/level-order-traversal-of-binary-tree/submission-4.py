# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        from collections import deque

        dic = {}
        q = deque()

        if root is None:
            return []


        q.append([0,root])

        while q:
            level, node = q.popleft()
            dic.setdefault(level, []).append(node.val)

            if node.left is not None:
                q.append([level+1, node.left])
            if node.right is not None:
                q.append([level+1, node.right])
        
        
        return list(dic.values())



        