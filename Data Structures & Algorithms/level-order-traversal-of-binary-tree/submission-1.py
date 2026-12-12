# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        from collections import deque
        q= deque()
        q.append(root)
        if root is None:
            return []
        lvl = [[root.val]]
        while q:
            sub_lvl = []
            for i in range(len(q)):
                elem = q.popleft()
                if elem.left:
                    q.append(elem.left)
                    sub_lvl.append(elem.left.val)
                if elem.right:
                    q.append(elem.right)
                    sub_lvl.append(elem.right.val)
            lvl.append(sub_lvl)
        lvl.pop()
        return lvl
                    



        