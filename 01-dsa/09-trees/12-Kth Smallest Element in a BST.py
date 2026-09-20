# Question:
# Given the root of a binary search tree and an integer k, return the kth smallest value
# in the tree.
#
# Example:
# Input: root = [3,1,4,null,2], k = 2
# Output: 2
#
# Idea:
# In-order traversal of a BST visits nodes in ascending order.
# So we can do an inorder traversal and stop once we have visited k nodes.
#
# Why it works:
# For a BST, inorder gives sorted order: left -> root -> right.
# The kth node visited in this traversal is the kth smallest element.
#
# Time Complexity: O(h + k)
# Space Complexity: O(h), where h is the tree height

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def kthSmallest(self, root: TreeNode | None, k: int) -> int:
        self.result = None
        self.count = 0

        def inorder(node):
            if not node:
                return

            inorder(node.left)
            self.count += 1
            if self.count == k:
                self.result = node.val
                return
            inorder(node.right)

        inorder(root)
        return self.result


# Example test
if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(1)
    root.right = TreeNode(4)
    root.left.right = TreeNode(2)

    result = Solution().kthSmallest(root, 2)
    print(result)
    assert result == 2
    print("Kth Smallest Element in a BST works.")
