# Question:
# Given the root of a binary tree, imagine you are standing on the right side of it.
# Return the values you can see from that side, ordered from top to bottom.
#
# Example:
# Input: root = [1,2,3,null,5,null,4]
# Output: [1,3,4]
#
# Idea:
# Use BFS level order traversal.
# For each level, the rightmost node is the one visible from the right side.
# So at every level, record the last node in that level.
#
# Why it works:
# In a level-order traversal, nodes are visited left-to-right at each level.
# Therefore, the last node in a level is the rightmost visible node for that level.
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
    def rightSideView(self, root: TreeNode | None):
        if not root:
            return []

        result = []
        queue = deque([root])

        while queue:
            level_size = len(queue)

            for i in range(level_size):
                node = queue.popleft()

                if i == level_size - 1:
                    result.append(node.val)

                if node.left:
                    queue.append(node.left)
                if node.right:
                    queue.append(node.right)

        return result


# Example test
if __name__ == "__main__":
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.left.right = TreeNode(5)
    root.right.right = TreeNode(4)

    result = Solution().rightSideView(root)
    print(result)
    assert result == [1, 3, 4]
    print("Binary Tree Right Side View works.")
