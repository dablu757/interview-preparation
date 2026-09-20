# Question:
# Given the roots of two binary trees, determine whether they are the same.
# Two trees are considered the same if they have the same structure and the same values.
#
# Example:
# Input: p = [1,2,3], q = [1,2,3]
# Output: true
#
# Idea:
# Compare the two trees at the same time.
# If both nodes are empty, they match.
# If one node is empty and the other is not, they do not match.
# If both nodes exist but their values differ, they do not match.
# Otherwise, recursively compare the left subtrees and the right subtrees.
#
# Why it works:
# A tree is the same as another tree only if every corresponding node matches in both value
# and structure. This recursive check ensures that all nodes are compared in the same positions.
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
    def isSameTree(self, p: TreeNode | None, q: TreeNode | None) -> bool:

        def solver(t1, t2):
            # Both nodes are empty -> same tree so far
            if t1 is None and t2 is None:
                return True

            # One node is empty and the other is not -> different structure
            if (t1 is None and t2 is not None) or (t1 is not None and t2 is None):
                return False

            # Compare left and right subtrees recursively
            left = solver(t1.left, t2.left)
            right = solver(t1.right, t2.right)

            # Current values must match, and both subtrees must match
            return (t1.val == t2.val) and left and right

        return solver(p, q)


# Example test
if __name__ == "__main__":
    p = TreeNode(1)
    p.left = TreeNode(2)
    p.right = TreeNode(3)

    q = TreeNode(1)
    q.left = TreeNode(2)
    q.right = TreeNode(3)

    result = Solution().isSameTree(p, q)
    print(result)
    assert result is True
    print("Same Tree works.")
