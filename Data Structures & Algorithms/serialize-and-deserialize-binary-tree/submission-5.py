# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Codec:
    
    # Encodes a tree to a single string.
    def serialize(self, root: Optional[TreeNode]) -> str:

        arr = []
        def preorder(root):
            if root is None:
                arr.append('#')
            else:
                arr.append(root.val)
                preorder(root.left)
                preorder(root.right)
    
        preorder(root)
        out = ','.join([str(i) for i in arr])
        return out
  




        
    # Decodes your encoded data to tree.
    def deserialize(self, data: str) -> Optional[TreeNode]:
        print(data)
        arr = iter([int(i) if i != '#' else i for i in data.split(',')])
       


        def preorder():
            if arr is not None:
                node = next(arr)

            if node == '#':
                return None
            else:
                node = TreeNode(node)

            node.left = preorder()
            node.right = preorder()

            return node
        
        return preorder()

         


            


       


        
