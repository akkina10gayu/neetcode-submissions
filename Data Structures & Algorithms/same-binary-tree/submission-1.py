# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        def same_tree(a,b):
            if not a or not b:
                return a==b
            else:
                return (a.val==b.val and same_tree(a.left,b.left) and same_tree(a.right,b.right))
        return same_tree(p,q)