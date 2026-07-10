# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
        answer = None
        def find_lca(node):
            nonlocal answer
            if node:
                if p.val<=node.val and q.val<=node.val:
                    find_lca(node.left)
                elif p.val>=node.val and q.val>=node.val:
                    find_lca(node.right)
                if (p.val<=node.val and q.val>=node.val) or (p.val>=node.val and q.val<=node.val):
                    answer = node
        find_lca(root)
        return answer