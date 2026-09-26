'''
Disjoint Set Union (DSU) / Union-Find

This structure supports:
- find(x): find the representative/root of x
- union(a, b): connect two sets together
- is_connected(a, b): check whether two elements are in the same set

Common use cases:
- cycle detection in undirected graphs
- connected components
- Kruskal's algorithm
'''


class DSU:
    def __init__(self, n: int):
        self.parent = list(range(n))
        self.size = [1] * n

    def find(self, x: int) -> int:
        # Path compression: flatten the tree so future lookups are faster.
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, a: int, b: int) -> bool:
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False  # already connected

        # Union by size: attach the smaller set under the larger set.
        if self.size[root_a] < self.size[root_b]:
            self.parent[root_a] = root_b
            self.size[root_b] += self.size[root_a]
        else:
            self.parent[root_b] = root_a
            self.size[root_a] += self.size[root_b]

        return True

    def is_connected(self, a: int, b: int) -> bool:
        return self.find(a) == self.find(b)


if __name__ == "__main__":
    dsu = DSU(6)

    edges = [(0, 1), (1, 2), (3, 4), (4, 5), (2, 3)]
    for u, v in edges:
        dsu.union(u, v)

    print("0 and 2 connected?", dsu.is_connected(0, 2))
    print("0 and 5 connected?", dsu.is_connected(0, 5))
    print("1 and 3 connected?", dsu.is_connected(1, 3))
