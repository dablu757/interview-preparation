'''
Topological Sort

A topological sort is valid only for a directed acyclic graph (DAG).
It produces a linear ordering of nodes such that for every directed edge
u -> v, node u appears before v.

Example:
Edges: [(0, 1), (0, 2), (1, 3), (2, 3)]
One valid ordering: [0, 1, 2, 3]
'''

from collections import deque
from typing import List, Tuple

# Explanation:
# Topological sort is used for directed acyclic graphs (DAGs).
#
# Each node has an indegree = number of incoming edges.
# Nodes with indegree 0 have no prerequisite and can be processed first.
# We put all such nodes in a queue.
#
# Then we repeatedly:
#   1. remove a node from the queue
#   2. add it to the answer order
#   3. reduce the indegree of its neighbors
#   4. when a neighbor becomes indegree 0, add it to the queue
#
# If we process all nodes, we got a valid topological order.
# If not all nodes are processed, the graph contains a cycle.
#
# Time complexity: O(V + E)
# Space complexity: O(V + E)


class Solution:
    def topoSort(self, n: int, edges: List[Tuple[int, int]]) -> List[int]:
        graph = [[] for _ in range(n)]
        indegree = [0] * n

        for u, v in edges:
            graph[u].append(v)
            indegree[v] += 1

        queue = deque()
        for node in range(n):
            if indegree[node] == 0:
                queue.append(node)

        order = []

        while queue:
            node = queue.popleft()
            order.append(node)

            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # If we did not process all nodes, the graph has a cycle.
        if len(order) != n:
            return []

        return order


if __name__ == "__main__":
    example = Solution()

    # DAG example
    edges = [(0, 1), (0, 2), (1, 3), (2, 3)]
    print("Topological order:", example.topoSort(4, edges))

    # Cycle example
    cycle_edges = [(0, 1), (1, 2), (2, 0)]
    print("Cycle example:", example.topoSort(3, cycle_edges))
