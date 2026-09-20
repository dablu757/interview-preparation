# Graph Cheat Sheet

Quick revision guide for graph problems.

## Core patterns

### 1) Graph traversal
- Use DFS or BFS when the question asks for reachability, connectivity, or visit order.
- BFS is best for shortest path in unweighted graphs.
- DFS is useful for connected components, cycles, and exploring structure.

### 2) Topological sort
- Use when the graph is directed and edges represent ordering constraints.
- Think: prerequisites, course schedules, task ordering.
- Use indegree counting + queue/stack.

### 3) Shortest path
- Unweighted: BFS
- Weighted, non-negative: Dijkstra
- Weighted with negative edges: Bellman-Ford / different approach

### 4) Union-Find / Disjoint Set
- Use when the task is about connectivity or grouping.
- Good for cycle detection in an undirected graph and components.

### 5) Cycle detection
- Undirected graph: DFS with parent tracking, or Union-Find
- Directed graph: DFS with a visiting state or Kahn’s algorithm

## Typical questions
- Number of connected components
- Course schedule / topological sort
- Shortest path in a grid or graph
- Clone graph
- Flood fill / island count
- Graph cycle detection
- Network connectivity problems

## Quick templates

### BFS
```python
from collections import deque

q = deque([start])
visited = {start}

while q:
    node = q.popleft()
    for nei in graph[node]:
        if nei not in visited:
            visited.add(nei)
            q.append(nei)
```

### DFS
```python
def dfs(node, parent):
    visited.add(node)
    for nei in graph[node]:
        if nei == parent:
            continue
        if nei in visited:
            continue
        dfs(nei, node)
```

### Topological sort
```python
from collections import deque

indeg = {node: 0 for node in graph}
for u in graph:
    for v in graph[u]:
        indeg[v] += 1

q = deque([n for n in indeg if indeg[n] == 0])
order = []
while q:
    node = q.popleft()
    order.append(node)
    for nei in graph[node]:
        indeg[nei] -= 1
        if indeg[nei] == 0:
            q.append(nei)
```

## Common mistakes
- Forgetting visited tracking in DFS/BFS
- Using BFS for weighted shortest paths without considering weights
- Confusing directed and undirected cycle detection
- Not handling disconnected graphs
- Not tracking parent in undirected DFS and accidentally revisiting the source

## Fast recall
- Need reachability? -> DFS/BFS
- Need shortest path in unweighted graph? -> BFS
- Need ordering with dependencies? -> topological sort
- Need connectivity groups? -> Union-Find or DFS
- Need cycle detection? -> visited + parent or indegrees

## Interview mindset
- Graph problems are usually about state and traversal.
- The key is choosing the correct representation: adjacency list, queue, stack, or union-find.
- Most graph solutions are just a systematic way to explore the graph while tracking visited states and dependencies.
