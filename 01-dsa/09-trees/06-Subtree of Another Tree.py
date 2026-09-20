# Question:
# Given the roots of two binary trees, root and subRoot, return whether there exists
# a node in root with the same value and structure as subRoot.
#
# Example:
# Input: root = [3,4,5,1,2], subRoot = [4,1,2]
# Output: true
#
# Idea:
# Traverse the main tree and check each node as a possible match.
# For each candidate node, compare that subtree against subRoot using the same-tree rules.
# If any candidate subtree matches, return True.
#
# Why it works:
# A subtree is present in root only if one of the nodes in root has the same value and shape
# as the entire subRoot tree. Checking every node in the main tree guarantees that we find it
# if it exists.
#
# Time Complexity: O(n * m) in the worst case
# Space Complexity: O(h + k), where h is the height of root and k is the height of subRoot

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:

        def isSame(p, q):
            # If both are empty, the subtrees are identical
            if not p and not q:
                return True

            # One is empty and the other is not -> different structure
            if (not p and q) or (not q and p):
                return False

            # Values must match, and the left/right subtrees must also match
            return (p.val == q.val) and isSame(p.left, q.left) and isSame(p.right, q.right)

        def helper(t1, t2):
            # If we reach the end of main tree, no match was found
            if not t1:
                return False

            # Check the current node as a potential root of the subtree match
            if isSame(t1, t2):
                return True

            # Search left and right subtrees of the main tree
            return helper(t1.left, t2) or helper(t1.right, t2)

        return helper(root, subRoot)


# Example test
if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(4)
    root.right = TreeNode(5)
    root.left.left = TreeNode(1)
    root.left.right = TreeNode(2)

    subRoot = TreeNode(4)
    subRoot.left = TreeNode(1)
    subRoot.right = TreeNode(2)

    result = Solution().isSubtree(root, subRoot)
    print(result)
    assert result is True
    print("Subtree of Another Tree works.")
