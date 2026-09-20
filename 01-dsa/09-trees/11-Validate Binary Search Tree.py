# Question:
# Given the root of a binary tree, determine whether it is a valid BST.
# A valid BST means:
# - every node in the left subtree is strictly smaller than the current node
# - every node in the right subtree is strictly greater than the current node
# - both subtrees must also be valid BSTs
#
# Example:
# Input: root = [2,1,3]
# Output: true
#
# Idea:
# Recursively validate each node against a valid range.
# For each node, keep the allowed lower and upper bounds.
# Left subtree must be in (lower, node.val)
# Right subtree must be in (node.val, upper)
#
# Why it works:
# A BST property is defined by value ranges. By checking each subtree within a valid range,
# we guarantee that every node respects the BST ordering rules.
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
    def isValidBST(self, root: TreeNode | None) -> bool:
        def dfs(node, low, high):
            if not node:
                return True

            if not (low < node.val < high):
                return False

            return dfs(node.left, low, node.val) and dfs(node.right, node.val, high)

        return dfs(root, float('-inf'), float('inf'))


# Example test
if __name__ == "__main__":
    root = TreeNode(2)
    root.left = TreeNode(1)
    root.right = TreeNode(3)

    result = Solution().isValidBST(root)
    print(result)
    assert result is True
    print("Validate Binary Search Tree works.")
