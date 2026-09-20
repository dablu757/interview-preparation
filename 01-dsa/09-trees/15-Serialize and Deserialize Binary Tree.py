# Question:
# Design an algorithm to serialize and deserialize a binary tree.
# There is no restriction on how to serialize the tree.
# You need to ensure that a serialized tree can be deserialized back to the original structure.
#
# Example:
# Input: root = [1,2,3,null,null,4,5]
# Output: "1,2,#,#,3,4,#,#,5"
#
# Idea:
# Use preorder traversal and encode every null child as '#'.
# This gives us enough information to rebuild the exact tree shape later.
#
# Why it works:
# In preorder, we visit root -> left -> right. If we also write '#' for missing children,
# then when deserializing we can rebuild the tree structure exactly by reading the values in the same order.
#
# Time Complexity: O(n)
# Space Complexity: O(n)

# Definition for a binary tree node.
class TreeNode(object):
    def __init__(self, x):
        self.val = x
        self.left = None
        self.right = None


class Codec:
    def serialize(self, root):
        sData = []

        def dfs(node):
            if not node:
                sData.append('#')
                return None

            sData.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(sData)

    def deserialize(self, data):
        values = data.split(',')
        self.idx = 0

        def dfs(values):
            if values[self.idx] == '#':
                self.idx += 1
                return None

            root = TreeNode(int(values[self.idx]))
            self.idx += 1
            root.left = dfs(values)
            root.right = dfs(values)
            return root

        return dfs(values)


# Example test
if __name__ == "__main__":
    root = TreeNode(1)
    root.left = TreeNode(2)
    root.right = TreeNode(3)
    root.right.left = TreeNode(4)
    root.right.right = TreeNode(5)

    codec = Codec()
    serialized = codec.serialize(root)
    restored = codec.deserialize(serialized)

    def inorder(node):
        if not node:
            return []
        return inorder(node.left) + [node.val] + inorder(node.right)

    print(serialized)
    print(inorder(restored))
    assert inorder(restored) == [2, 1, 4, 3, 5]
    print("Serialize and Deserialize Binary Tree works.")
