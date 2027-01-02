# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        # Store inorder indices for O(1) lookup
        inorder_map = {val: i for i, val in enumerate(inorder)}

        self.pre_idx = 0

        def construct(left, right):
            # No nodes in this subtree
            if left > right:
                return None

            # First element in preorder is the root
            root_val = preorder[self.pre_idx]
            self.pre_idx += 1

            root = TreeNode(root_val)

            # Find root position in inorder
            mid = inorder_map[root_val]

            # Build left and right subtrees
            root.left = construct(left, mid - 1)
            root.right = construct(mid + 1, right)

            return root

        return construct(0, len(inorder) - 1)