# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        if not root:
            return -1
        
        result = []
        
        def help(root):

            if not root:
                return

            if len(result) >= k:
                return
            
            help(root.left)
            result.append(root.val)
            help(root.right)

        help(root)
        
        return result[k-1]
