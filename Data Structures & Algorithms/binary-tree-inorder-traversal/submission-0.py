# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        

        result = []

        def help(root):

            if not root:
                return 
            
            help(root.left)
            result.append(root.val)
            help(root.right)
        
        help(root)

        return result