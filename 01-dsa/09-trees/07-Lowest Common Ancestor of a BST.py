# Question:
# Given a binary search tree (BST), find the lowest common ancestor (LCA)
# of two given nodes, p and q.
#
# Example:
# Input: root = [6,2,8,0,4,7,9, null, null, 3,5], p = 2, q = 8
# Output: 6
#
# Idea:
# Recursively search the tree. If current root is one of the target nodes,
# return it immediately. Then look left and right.
# If both subtrees return values, the current node is the LCA.
# If only one side returns a value, that side contains the ancestor.
#
# Why it works:
# The LCA is the deepest node where both target paths meet. This recursive logic returns
# the first shared ancestor while correctly handling the case where one target is the current node.
#
# Time Complexity: O(h)
# Space Complexity: O(h)

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def lowestCommonAncestor(self, root, p, q):

        if not root:
            return None

        # If current node is p or q
        if root == p or root == q:
            return root

        left = self.lowestCommonAncestor(root.left, p, q)
        right = self.lowestCommonAncestor(root.right, p, q)

        # p and q are found in different subtrees
        if left and right:
            return root

        # Both are on the same side
        return left if left else right


# Example test
if __name__ == "__main__":
    root = TreeNode(6)
    root.left = TreeNode(2)
    root.right = TreeNode(8)
    root.left.left = TreeNode(0)
    root.left.right = TreeNode(4)
    root.left.right.left = TreeNode(3)
    root.left.right.right = TreeNode(5)
    root.right.left = TreeNode(7)
    root.right.right = TreeNode(9)

    p = root.left
    q = root.right

    result = Solution().lowestCommonAncestor(root, p, q)
    print(result.val)
    assert result.val == 6
    print("Lowest Common Ancestor works.")
