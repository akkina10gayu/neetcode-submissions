# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        
        from collections import deque
        q = deque()

        q.append(root)
        result = []

        while q:
            last_ind = len(q)-1
            for i in range(len(q)):
                if i==last_ind:
                    is_right = True
                else:
                    is_right = False
                node = q.popleft()
                if is_right:
                    result.append(node.val)
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
        
        return result
                