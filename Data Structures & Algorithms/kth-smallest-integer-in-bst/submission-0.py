# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        element = -1
        count = 0
        def find_kth_small(node):
            nonlocal element
            nonlocal count
            if node:
                find_kth_small(node.left)
                count += 1
                if count == k:
                    element = node.val
                find_kth_small(node.right)
        
        find_kth_small(root)
        return element