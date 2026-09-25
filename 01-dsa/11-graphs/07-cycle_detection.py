'''
Cycle detection in graphs

This file contains both:
1. Undirected graph cycle detection using DFS + parent tracking
2. Directed graph cycle detection using DFS colors / topological sort

A cycle exists if a node is revisited through an edge that is not the parent edge.
For directed graphs, a cycle exists if we see a node in the current recursion stack.
'''

from collections import defaultdict, deque
from typing import List, Dict, Set, Tuple


# -----------------------------
# Undirected graph cycle detection
# -----------------------------
# Intuition:
# In an undirected graph, a cycle appears when we encounter a neighbor that has
# already been visited but is not the node's direct parent.
#
# Why parent check matters:
# For a tree edge, the parent is already visited but should be ignored.
# For a true cycle, we will see an already-visited node that is not the parent.
#
# Example:
# 0 - 1 - 2
#     \ |
#       3
# Here 0 -> 1 -> 2 -> 3 -> 1 creates a cycle, and when DFS sees 1 again
# from 3 with parent = 2, it knows this is not just the tree edge, so a cycle exists.
class UndirectedGraphCycleDetection:
    def has_cycle(self, n: int, edges: List[Tuple[int, int]]) -> bool:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = [False] * n

        def dfs(node: int, parent: int) -> bool:
            visited[node] = True

            for neighbor in graph[node]:
                if not visited[neighbor]:
                    if dfs(neighbor, node):
                        return True
                elif neighbor != parent:
                    return True

            return False

        for node in range(n):
            if not visited[node] and dfs(node, -1):
                return True

        return False


# -----------------------------
# Directed graph cycle detection
# -----------------------------
# Intuition:
# In a directed graph, if DFS reaches a node that is already in the current call
# stack, then there is a cycle.
#
# We keep 3 states for each node:
#   0 = unvisited
#   1 = currently visiting
#   2 = fully processed
#
# If we see a node in state 1, it means we are on a path that leads back to itself,
# which is exactly a cycle in a directed graph.
class DirectedGraphCycleDetection:
    def has_cycle(self, n: int, edges: List[Tuple[int, int]]) -> bool:
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)

        state = [0] * n  # 0 = unvisited, 1 = visiting, 2 = visited

        def dfs(node: int) -> bool:
            state[node] = 1

            for neighbor in graph[node]:
                if state[neighbor] == 1:
                    return True
                if state[neighbor] == 0 and dfs(neighbor):
                    return True

            state[node] = 2
            return False

        for node in range(n):
            if state[node] == 0 and dfs(node):
                return True

        return False


# -----------------------------
# Alternative: Topological sort for directed graph
# -----------------------------
# Intuition:
# A directed acyclic graph (DAG) has a topological ordering where every edge goes
# from earlier to later nodes. If a cycle exists, no such ordering is possible.
#
# We build indegrees and repeatedly remove nodes with indegree 0.
# If we process all nodes, there was no cycle. If some nodes remain, a cycle exists.
class DirectedGraphCycleDetectionTopo:
    def has_cycle(self, n: int, edges: List[Tuple[int, int]]) -> bool:
        graph = [[] for _ in range(n)]
        indegree = [0] * n

        for u, v in edges:
            graph[u].append(v)
            indegree[v] += 1

        queue = deque([node for node in range(n) if indegree[node] == 0])
        processed = 0

        while queue:
            node = queue.popleft()
            processed += 1

            for neighbor in graph[node]:
                indegree[neighbor] -= 1
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        return processed != n


if __name__ == "__main__":
    # Undirected examples
    assert UndirectedGraphCycleDetection().has_cycle(3, [(0, 1), (1, 2), (2, 0)]) is True
    assert UndirectedGraphCycleDetection().has_cycle(3, [(0, 1), (1, 2)]) is False
    assert UndirectedGraphCycleDetection().has_cycle(4, [(0, 1), (1, 2), (2, 3)]) is False

    # Directed examples
    assert DirectedGraphCycleDetection().has_cycle(4, [(0, 1), (1, 2), (2, 3), (3, 0)]) is True
    assert DirectedGraphCycleDetection().has_cycle(4, [(0, 1), (1, 2), (2, 3)]) is False
    assert DirectedGraphCycleDetection().has_cycle(3, [(0, 1), (1, 2), (2, 1)]) is True

    # Topological sort version sanity check
    assert DirectedGraphCycleDetectionTopo().has_cycle(4, [(0, 1), (1, 2), (2, 3)]) is False
    assert DirectedGraphCycleDetectionTopo().has_cycle(4, [(0, 1), (1, 2), (2, 0)]) is True

    print("All cycle detection tests passed.")
