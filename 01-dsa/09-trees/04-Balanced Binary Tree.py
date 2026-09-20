# Question:
# Given a binary tree, determine whether it is height-balanced.
# A binary tree is height-balanced if the left and right subtrees of every node
# differ in height by at most 1.
#
# Example:
# Input: root = [3,9,20,null,null,15,7]
# Output: true
#
# Idea:
# Recursively compute the height of each subtree.
# At each node, check whether the difference between left and right subtree heights is <= 1.
# If any node is unbalanced, return False immediately.
#
# Why it works:
# A tree is balanced only if every node individually satisfies the balance condition.
# By checking each node while computing subtree heights in one post-order traversal,
# we can detect imbalance efficiently.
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
    def isBalanced(self, root: TreeNode | None) -> bool:
        def dfs(node):
            # Empty tree has height 0
            if not node:
                return 0

            # Get heights of left and right subtrees
            left = dfs(node.left)
            right = dfs(node.right)

            # If either subtree is already unbalanced, propagate the signal upward
            if left == -1 or right == -1:
                return -1

            # A node is unbalanced if the height difference is greater than 1
            if abs(left - right) > 1:
                return -1

            # Otherwise, return the height of this subtree
            return 1 + max(left, right)

        # If the root's DFS result is -1, the tree is unbalanced
        return dfs(root) != -1


# Example test
if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    result = Solution().isBalanced(root)
    print(result)
    assert result is True
    print("Balanced Binary Tree works.")
