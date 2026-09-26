'''
261. Graph Valid Tree

Given n nodes labeled from 0 to n - 1 and a list of undirected edges,
determine whether these edges form a valid tree.

A valid tree must satisfy two conditions:
1. It has exactly n - 1 edges
2. It is connected and acyclic

For an undirected graph, DFS with parent tracking is the standard approach:
- if we see an already visited neighbor that is not the parent, a cycle exists
- if the DFS does not visit all nodes, the graph is disconnected

Time complexity: O(n + e)
Space complexity: O(n + e)
'''

from typing import List


class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # A valid tree with n nodes must have exactly n - 1 edges.
        if n <= 1:
            return True
        if len(edges) != n - 1:
            return False

        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = [False] * n

        def dfs(node: int, parent: int) -> bool:
            visited[node] = True

            for neighbor in graph[node]:
                if neighbor == parent:
                    continue
                if visited[neighbor]:
                    return False
                if not dfs(neighbor, node):
                    return False

            return True

        if not dfs(0, -1):
            return False

        return all(visited)


class DSUSolution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if n <= 1:
            return True
        if len(edges) != n - 1:
            return False

        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a: int, b: int) -> bool:
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return False

            if size[root_a] < size[root_b]:
                parent[root_a] = root_b
                size[root_b] += size[root_a]
            else:
                parent[root_b] = root_a
                size[root_a] += size[root_b]
            return True

        for u, v in edges:
            if not union(u, v):
                return False

        # If all edges connect the nodes without cycles and there are exactly n-1 edges,
        # then it must be a single connected component.
        return len({find(i) for i in range(n)}) == 1


if __name__ == "__main__":
    cases = [
        (5, [[0, 1], [0, 2], [0, 3], [1, 4]], True),
        (1, [], True),
        (2, [[0, 1]], True),
        (5, [[0, 1], [1, 2], [2, 3], [3, 0], [3, 4]], False),
        (5, [[0, 1], [1, 2], [2, 3]], False),
        (4, [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2]], False),
    ]

    for n, edges, expected in cases:
        assert Solution().validTree(n, edges) is expected
        assert DSUSolution().validTree(n, edges) is expected

    print("All valid tree tests passed for both DFS and DSU solutions.")
