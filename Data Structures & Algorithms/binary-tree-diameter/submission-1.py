# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        res = -2
        def depth(node):
            nonlocal res
            if node is None:
                return -1
            h_left = depth(node.left)
            h_right = depth(node.right)
            res = max(res,h_left+h_right+2)
            return 1 + max(h_left,h_right)
        
        depth(root)
        return res
        
            
        