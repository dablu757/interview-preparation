# Explanation:
# A node is "good" if its value is greater than or equal to the maximum value seen
# on the path from the root to that node.
#
# We do a DFS and carry a running maximum (max_so_far) down the tree.
# At each node:
# - if node.val >= max_so_far, it is a good node, so count it
# - then update max_so_far = max(max_so_far, node.val)
# - recurse into left and right children with the new max_so_far
#
# Example:
# root = [3,1,4,3,null,1,5]
# answer = 4
#
# Why it works:
# For every path from the root to a node, we only care about the highest value seen so far.
# If the current value is at least that max, it qualifies as a good node.
#
# Time: O(n)
# Space: O(h)

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


class Solution:
    def goodNodes(self, root: TreeNode | None) -> int:
        def dfs(node, max_so_far):
            if not node:
                return 0

            count = 1 if node.val >= max_so_far else 0
            count += dfs(node.left, max(node.val, max_so_far))
            count += dfs(node.right, max(node.val, max_so_far))
            return count

        return dfs(root, float('-inf'))


# Quick test
if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(1)
    root.right = TreeNode(4)
    root.left.left = TreeNode(3)
    root.right.left = TreeNode(1)
    root.right.right = TreeNode(5)

    print(Solution().goodNodes(root))
    assert Solution().goodNodes(root) == 4
    print("Good node count is correct.")
