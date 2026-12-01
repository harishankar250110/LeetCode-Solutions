# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSymmetric(self, root: TreeNode | None) -> bool:
        def is_mirror(left: TreeNode | None, right: TreeNode | None) -> bool:
            if not left and not right:
                return True
            if not left or not right or left.val != right.val:
                return False
            return is_mirror(left.left, right.right) and is_mirror(
                left.right, right.left
            )

        return is_mirror(root.left, root.right) if root else True 