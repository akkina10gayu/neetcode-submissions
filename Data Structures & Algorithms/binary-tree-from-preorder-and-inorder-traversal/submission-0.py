# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        inorder_val_ind = {}
        for i in range(len(inorder)):
            inorder_val_ind[inorder[i]] = i

        def build_subtree(pre_start, in_start, size):
            if size==0:
                return None
            root_val = preorder[pre_start]
            in_root_ind = inorder_val_ind[root_val]
            left_size = in_root_ind - in_start
            left_child = build_subtree(pre_start+1, in_start, left_size)

            right_size = size-left_size-1
            right_child = build_subtree(pre_start+left_size+1, in_root_ind+1, right_size)

            return TreeNode(root_val, left_child, right_child)
        
        return build_subtree(0,0,len(inorder))
