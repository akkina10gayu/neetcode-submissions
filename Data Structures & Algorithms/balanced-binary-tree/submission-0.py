# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        is_balanced = True

        def find_depth(node):
            nonlocal is_balanced
            if not node:
                return 0
            else:
                left_depth = find_depth(node.left)
                right_depth = find_depth(node.right)
                if abs(left_depth-right_depth)>1:
                    is_balanced = False
                return max(left_depth, right_depth)+1

        find_depth(root)
        return is_balanced