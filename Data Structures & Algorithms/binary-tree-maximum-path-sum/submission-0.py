# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max_sum = float('-inf')

        def dfs(node):
            if not node:
                return 0

            # Maximum path sum from left and right children
            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            # Path passing through the current node
            current_sum = node.val + left + right

            # Update global maximum
            self.max_sum = max(self.max_sum, current_sum)

            # Return maximum one-sided path to the parent
            return node.val + max(left, right)

        dfs(root)
        return self.max_sum