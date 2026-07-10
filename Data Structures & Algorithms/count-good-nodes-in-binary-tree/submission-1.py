# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        # change it to dfs
        if not root:
            return 0
        from collections import deque
        q = deque()

        max_val = float("-inf")
        gd_node_count = 0
        q.append((root, max_val))
        while q:
            for _ in range(len(q)):
                node, max_val = q.popleft()
                if max_val <= node.val:
                    gd_node_count += 1
                max_val = max(max_val, node.val)
                if node.left:
                    q.append((node.left, max_val))
                if node.right:
                    q.append((node.right, max_val))
        return gd_node_count
