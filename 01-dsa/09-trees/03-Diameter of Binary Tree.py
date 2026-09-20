# Question:
# Given the root of a binary tree, return the diameter of the tree.
# The diameter of a binary tree is the number of edges on the longest path between
# any two nodes in the tree. This path may or may not pass through the root.
#
# Example:
# Input: root = [1,2,3,4,5]
# Output: 3
#
# Idea:
# For every node, compute:
# 1) the height of its left subtree
# 2) the height of its right subtree
# Then the diameter through this node is left_height + right_height.
# Track the maximum value across all nodes.
#
# Why it works:
# Every possible diameter must pass through some node, so checking each node as a potential
# midpoint and computing the longest path through it is enough. We can do this in one DFS.
#
# Time Complexity: O(n)
# Space Complexity: O(h) where h is the tree height

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def diameterOfBinaryTree(self, root: TreeNode | None) -> int:
        self.best = 0

        def dfs(node):
            if not node:
                return 0

            left = dfs(node.left)
            right = dfs(node.right)

            self.best = max(self.best, left + right)
            return 1 + max(left, right)

        dfs(root)
        return self.best


# Example test
if __name__ == "__main__":
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.left = TreeNode(4)
    root.left.right = TreeNode(5)

    result = Solution().diameterOfBinaryTree(root)
    print(result)
    assert result == 3
    print("Diameter of Binary Tree works.")
