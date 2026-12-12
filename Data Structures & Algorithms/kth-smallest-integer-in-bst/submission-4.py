# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:

        node_lst = []
        def dfs(node):
            if node is None or len(node_lst) == k:
                return
            dfs(node.left)
            #if len(node_lst) == k:
                #return
            node_lst.append(node.val)
            dfs(node.right)
        dfs(root)
        return node_lst[k-1]


        