# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:

        result = []
        
        def help(root, targetSum):

            if not root:
                return False

            result.append(root.val)
            
            if (not root.left and not root.right) and sum(result) == targetSum:
                return True

            if help(root.left, targetSum):
                return True
            
            if help(root.right, targetSum):
                return True
            
            result.pop()

            return False
        return help(root, targetSum)