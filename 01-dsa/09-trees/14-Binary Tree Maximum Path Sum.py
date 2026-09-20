# Question:
# Given a non-empty binary tree, find the maximum path sum.
# A path may start and end at any nodes in the tree and must go downwards.
#
# Example:
# Input: root = [1,2,3]
# Output: 6
#
# Explanation:
# For each node, we compute the best downward path that starts at this node and goes down.
# That value is:
#   node.val + max(0, best_left, best_right)
#
# We also track the best path that passes through this node:
#   node.val + left_gain + right_gain
#
# The key trick is to ignore negative contributions from one side when deciding the best
# downward path, because a path that goes downward should not be worse than stopping at the node.
#
# Why it works:
# The maximum path through a node must use the best downward path from the left and the best
# downward path from the right. We update the global maximum whenever a better path is found.
#
# Time Complexity: O(n)
# Space Complexity: O(h), where h is the tree height

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        self.best = float('-inf')

        def dfs(node):
            if not node:
                return 0

            left = max(0, dfs(node.left))
            right = max(0, dfs(node.right))

            self.best = max(self.best, node.val + left + right)
            return node.val + max(left, right)

        dfs(root)
        return self.best


# Example test
if __name__ == "__main__":
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)

    result = Solution().maxPathSum(root)
    print(result)
    assert result == 6
    print("Binary Tree Maximum Path Sum works.")
