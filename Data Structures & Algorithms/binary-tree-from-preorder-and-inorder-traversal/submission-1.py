# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder, inorder):
        index_of = {val: i for i, val in enumerate(inorder)}
        pre_i = 0

        def build(left, right):
            nonlocal pre_i
            if left > right:
                return None

            root = TreeNode(preorder[pre_i])
            pre_i += 1
            mid = index_of[root.val]

            root.left = build(left, mid - 1)
            root.right = build(mid + 1, right)
            return root

        return build(0, len(inorder) - 1)

        