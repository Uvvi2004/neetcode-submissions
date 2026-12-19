# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def hasPathSum(self, root: Optional[TreeNode], targetSum: int) -> bool:

        result = 0
        
        def help(root, targetSum, result):

            if not root:
                return False

            result += root.val
            
            if (not root.left and not root.right) and result == targetSum:
                return True

            if help(root.left, targetSum, result):
                return True
            
            if help(root.right, targetSum, result):
                return True
            
            result -= root.val

            return False
        return help(root, targetSum, result)