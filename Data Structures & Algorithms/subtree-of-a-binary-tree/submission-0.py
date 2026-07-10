# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        def same_tree(r, sub):
            if not r or not sub:
                return r==sub
            else:
                return (r.val==sub.val and same_tree(r.left,sub.left) and same_tree(r.right,sub.right))
        
        if not root:
            return False
        
        return (same_tree(root,subRoot) or self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot))

