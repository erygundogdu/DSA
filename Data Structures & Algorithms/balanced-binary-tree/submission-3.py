# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:

        def depth(node):
            if node is None:
                return -1
            h_left = depth(node.left)
            h_right = depth(node.right)
            if h_left == -10 or h_right == -10:
                return -10
            if abs(h_left - h_right) > 1:
                return -10
            return 1 + max(h_right,h_left)
        res = depth(root)
        if res == -10:
            return False
        return True
        