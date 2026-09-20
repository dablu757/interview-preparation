# Question:
# Given the root of a binary tree, return the level order traversal of its nodes' values.
# (i.e., from left to right, level by level).
#
# Example:
# Input: root = [3,9,20,null,null,15,7]
# Output: [[3],[9,20],[15,7]]
#
# Idea:
# Use BFS with a queue.
# Start with the root in the queue.
# Process nodes level by level: take the current queue size, collect all nodes at that level,
# append their values, and then enqueue their children.
#
# Why it works:
# A queue naturally preserves breadth-first order. By processing one level at a time,
# we ensure nodes are added to the result in the correct traversal order.
#
# Time Complexity: O(n)
# Space Complexity: O(w), where w is the maximum width of the tree

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


from collections import deque


class Solution:
    def levelOrder(self, root: TreeNode | None):
        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            level_size = len(queue)
            current_level = []

            for _ in range(level_size):
                node = queue.popleft()
                current_level.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

            result.append(current_level)

        return result


# Example test
if __name__ == "__main__":
    root = TreeNode(3)
    root.left = TreeNode(9)
    root.right = TreeNode(20)
    root.right.left = TreeNode(15)
    root.right.right = TreeNode(7)

    result = Solution().levelOrder(root)
    print(result)
    assert result == [[3], [9, 20], [15, 7]]
    print("Binary Tree Level Order Traversal works.")
