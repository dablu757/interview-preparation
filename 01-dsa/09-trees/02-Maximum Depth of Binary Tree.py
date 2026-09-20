# Question:
# Given the root of a binary tree, return its maximum depth.
# The maximum depth is the number of nodes along the longest path from the root node
# down to the farthest leaf node.
#
# Example:
# Input: root = [3,9,20,null,null,15,7]
# Output: 3
#
# Idea:
# A tree's depth is 1 + max(depth of left subtree, depth of right subtree).
# If the node is empty, its depth is 0.
# This naturally fits a recursive DFS approach.
#
# Why it works:
# Each recursive call computes the depth of one subtree. The overall depth of the current
# node is determined by whichever subtree is deeper, so we take the maximum of the two.
# When we hit a null node, we return 0, which stops the recursion cleanly.

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def maxDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0

        return 1 + max(self.maxDepth(root.left), self.maxDepth(root.right))


# Example test
if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    result = Solution().maxDepth(root)
    print(result)
    assert result == 3
    print("Maximum Depth of Binary Tree works.")
