'''
133. Clone Graph

Given a reference to a node in a connected undirected graph, return a deep copy
of the graph.

Each node in the graph contains an integer val and a list of its neighbors.

Example:
1 --- 2
|    |
4 --- 3

The graph is connected and all nodes can be reached from node 1.
'''

from typing import List, Optional


class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


class Solution:
    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:
        if node is None:
            return None

        visited = {}

        def dfs(current: Node) -> Node:
            if current in visited:
                return visited[current]

            clone = Node(current.val)
            visited[current] = clone

            for neighbor in current.neighbors:
                clone.neighbors.append(dfs(neighbor))

            return clone

        return dfs(node)


# Optional: iterative BFS version
class BFSCloneGraphSolution:
    def cloneGraph(self, node: Optional[Node]) -> Optional[Node]:
        if node is None:
            return None

        from collections import deque

        visited = {node: Node(node.val)}
        queue = deque([node])

        while queue:
            current = queue.popleft()

            for neighbor in current.neighbors:
                if neighbor not in visited:
                    visited[neighbor] = Node(neighbor.val)
                    queue.append(neighbor)
                visited[current].neighbors.append(visited[neighbor])

        return visited[node]


if __name__ == "__main__":
    def build_graph() -> Node:
        node1 = Node(1)
        node2 = Node(2)
        node3 = Node(3)
        node4 = Node(4)

        node1.neighbors = [node2, node4]
        node2.neighbors = [node1, node3]
        node3.neighbors = [node2, node4]
        node4.neighbors = [node1, node3]

        return node1

    def are_equal(a: Optional[Node], b: Optional[Node]) -> bool:
        if a is None or b is None:
            return a is b

        if a.val != b.val:
            return False

        if len(a.neighbors) != len(b.neighbors):
            return False

        visited = {}
        stack = [(a, b)]

        while stack:
            left, right = stack.pop()

            if left is right:
                continue

            if left.val != right.val:
                return False

            pair = (id(left), id(right))
            if pair in visited:
                continue
            visited[pair] = True

            left_map = {n.val: n for n in left.neighbors}
            right_map = {n.val: n for n in right.neighbors}

            if set(left_map.keys()) != set(right_map.keys()):
                return False

            for val in left_map:
                if left_map[val] is left:
                    continue
                if right_map[val] is right:
                    continue
                stack.append((left_map[val], right_map[val]))

        return True

    graph = build_graph()
    clone = Solution().cloneGraph(graph)

    assert clone is not graph
    assert clone.val == graph.val
    assert are_equal(graph, clone)
    assert clone.neighbors[0] is not graph.neighbors[0]

    print("All Clone Graph tests passed.")
