# Question:
# Given two integer arrays, preorder and inorder, which represent the same binary tree,
# reconstruct the original tree.
#
# Example:
# Input: preorder = [3,9,20,15,7], inorder = [9,3,15,20,7]
# Output: [3,9,20,null,null,15,7]
#
# Idea:
# In preorder, every root is visited before its left and right children.
# In inorder, the root splits the array into left subtree and right subtree values.
# So we recursively take the next preorder value as the root, find the root in inorder,
# and then build left and right subtrees from the corresponding ranges.
#
# Why it works:
# The preorder sequence tells us the root-first order, while inorder tells us the exact left/right
# split around the root. That is enough to reconstruct the tree uniquely.
#
# Time Complexity: O(n)
# Space Complexity: O(n)

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def buildTree(self, preorder, inorder):
        inorderIndex = {val: i for i, val in enumerate(inorder)}
        self.idx = 0
        n = len(preorder) - 1

        def helper(left, right):
            if left > right:
                return None

            rootNodeVal = preorder[self.idx]
            self.idx += 1

            root = TreeNode(rootNodeVal)

            mid = inorderIndex[rootNodeVal]
            root.left = helper(left, mid - 1)
            root.right = helper(mid + 1, right)
            return root

        return helper(0, n)


# Example test
if __name__ == "__main__":
    preorder = [3, 9, 20, 15, 7]
    inorder = [9, 3, 15, 20, 7]

    root = Solution().buildTree(preorder, inorder)

    def inorder_traversal(node):
        if not node:
            return []
        return inorder_traversal(node.left) + [node.val] + inorder_traversal(node.right)

    print(inorder_traversal(root))
    assert inorder_traversal(root) == [9, 3, 15, 20, 7]
    print("Construct Binary Tree from Preorder and Inorder Traversal works.")
