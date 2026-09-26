'''
323. Number of Connected Components in an Undirected Graph

Given n nodes labeled from 0 to n - 1 and a list of edges,
return the number of connected components in the undirected graph.

Example:
n = 5
edges = [[0, 1], [1, 2], [3, 4]]
Output: 2

Explanation:
- Component 1: 0, 1, 2
- Component 2: 3, 4

Approach 1: DFS / BFS
- Build an adjacency list
- Traverse each unvisited node and mark its component
- Count how many DFS starts happen

Approach 2: DSU / Union-Find
- Each node starts as its own parent
- Union each edge's endpoints
- Count how many distinct roots remain

Time complexity:
- DFS: O(n + e)
- DSU: O((n + e) * alpha(n))

Space complexity:
- DFS: O(n + e)
- DSU: O(n)
'''

from typing import List


class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Build adjacency list
        graph = [[] for _ in range(n)]
        for u, v in edges:
            graph[u].append(v)
            graph[v].append(u)

        visited = [False] * n
        components = 0

        def dfs(node: int) -> None:
            visited[node] = True
            for neighbor in graph[node]:
                if not visited[neighbor]:
                    dfs(neighbor)

        # Count how many connected components exist
        for node in range(n):
            if not visited[node]:
                dfs(node)
                components += 1

        return components


class DSUSolution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        parent = list(range(n))
        size = [1] * n

        def find(x: int) -> int:
            if parent[x] != x:
                parent[x] = find(parent[x])
            return parent[x]

        def union(a: int, b: int) -> None:
            root_a = find(a)
            root_b = find(b)

            if root_a == root_b:
                return

            if size[root_a] < size[root_b]:
                parent[root_a] = root_b
                size[root_b] += size[root_a]
            else:
                parent[root_b] = root_a
                size[root_a] += size[root_b]

        for u, v in edges:
            union(u, v)

        # Number of connected components = number of distinct roots
        return len({find(i) for i in range(n)})


if __name__ == "__main__":
    test_cases = [
        (5, [[0, 1], [1, 2], [3, 4]], 2),
        (5, [[0, 1], [1, 2], [2, 3], [3, 4]], 1),
        (5, [], 5),
        (3, [[0, 1]], 2),
        (4, [[0, 1], [2, 3]], 2),
        (6, [[0, 1], [1, 2], [3, 4]], 3),
    ]

    for n, edges, expected in test_cases:
        assert Solution().countComponents(n, edges) == expected
        assert DSUSolution().countComponents(n, edges) == expected

    print("All connected components tests passed for both DFS and DSU solutions.")
