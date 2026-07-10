# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        prev = float("-inf")
        is_bst = True
        def validate(node):
            nonlocal prev
            nonlocal is_bst
            if node:
                validate(node.left)
                if prev>=node.val:
                    is_bst = False
                prev = node.val
                validate(node.right)
        
        validate(root)
        return is_bst