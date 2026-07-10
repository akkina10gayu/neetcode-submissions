# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        max_dia = 0
        def find_depth(node):
            nonlocal max_dia
            if not node:
                return 0
            else:
                left_depth = find_depth(node.left)
                right_depth = find_depth(node.right)
                max_dia = max(max_dia, left_depth+right_depth)
                return max(left_depth, right_depth) + 1
        
        find_depth(root)
        return max_dia