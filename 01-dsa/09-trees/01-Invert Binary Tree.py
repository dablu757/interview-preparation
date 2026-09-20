# Question:
# Given the root of a binary tree, invert the tree, and return its root.
# In other words, swap every left child with its right child.
#
# Example:
# Input: root = [4,2,7,1,3,6,9]
# Output: [4,7,2,null,null,9,6,1,3]
#
# Idea:
# For every node, swap its left and right children.
# Then recursively do the same for the new left subtree and the new right subtree.
# Base case: if the node is None, stop and return.
#
# Why it works:
# Each recursive call handles one node at a time, and swapping the children at that node
# effectively flips the whole subtree beneath it. When the recursion reaches the leaves,
# all subtrees have been inverted.

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def invertTree(self, root: TreeNode | None) -> TreeNode | None:

        def invert(node):
            if not node:
                return None

            # Swap children at the current node
            node.left, node.right = node.right, node.left

            # Recurse on both subtrees
            invert(node.left)
            invert(node.right)
            return node

        return invert(root)


# Example test
if __name__ == "__main__":
    root = TreeNode(4)
    root.left = TreeNode(2)
    root.right = TreeNode(7)
    root.left.left = TreeNode(1)
    root.left.right = TreeNode(3)
    root.right.left = TreeNode(6)
    root.right.right = TreeNode(9)

    result = Solution().invertTree(root)

    def inorder(node):
        if not node:
            return []
        return inorder(node.left) + [node.val] + inorder(node.right)

    print(inorder(result))
    assert inorder(result) == [9, 7, 6, 4, 3, 2, 1]
    print("Invert Binary Tree works.")
