'''
684. Redundant Connection

Given an undirected graph with n nodes labeled from 1 to n, there are n edges.
One edge is extra and creates a cycle. Return that edge.

Idea:
- A tree with n nodes has exactly n - 1 edges.
- Since this graph has n edges, one edge is redundant.
- If we connect two nodes already in the same set, a cycle is formed.
- That edge is the answer.

This uses DSU / Union-Find with path compression and union by size.
'''


class Dsu:
    def __init__(self, n: int) -> None:
        self.parent = [i for i in range(n + 1)]
        self.size = [1] * (n + 1)

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> bool:
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return True  # cycle found

        if self.size[root_a] < self.size[root_b]:
            self.parent[root_a] = root_b
            self.size[root_b] += self.size[root_a]
        else:
            self.parent[root_b] = root_a
            self.size[root_a] += self.size[root_b]

        return False


class Solution:
    def findRedundantConnection(self, edges: list[list[int]]) -> list[int]:
        n = len(edges)
        if not n:
            return []

        dsu = Dsu(n)

        for u, v in edges:
            if dsu.union(u, v):
                return [u, v]

        return []


if __name__ == "__main__":
    assert Solution().findRedundantConnection([[1, 2], [1, 3], [2, 3], [3, 4]]) == [2, 3]
    assert Solution().findRedundantConnection([[1, 2], [2, 3], [3, 4], [4, 1], [1, 5]]) == [4, 1]
    assert Solution().findRedundantConnection([[1, 2], [2, 3], [3, 4], [1, 4]]) == [1, 4]
    assert Solution().findRedundantConnection([[1, 2], [2, 3], [3, 1], [3, 4], [4, 5], [5, 6], [6, 4]]) == [3, 1]

    print("All tests passed for the user's DSU solution.")
