# Advanced Mixed Cheat Sheet

Quick revision guide for cross-pattern and advanced interview problems.

## Core ideas

### 1) Hybrid strategy
- Many advanced problems combine patterns from greedy, DP, DFS, BFS, heap, and stack.
- The first task is always to identify the real bottleneck: ordering, path, state, or choice.

### 2) Greedy + validation
- Use when the answer is built step by step and each choice is locally best.
- Check whether the greedy choice can be proved to work.

### 3) DP + optimization
- Use when the problem needs repeated subproblems under different states.
- The optimization is often the real challenge, not the recurrence itself.

### 4) Graph + heap / queue
- Use when the task involves shortest path, minimum cost, or dynamic traversal.
- Dijkstra, BFS, and topological sort often appear in mixed questions.

### 5) Stack + monotonic ordering
- Use when the problem is about previous/next greater/smaller values or valid bracket-like structure.
- Monotonic stacks are common in advanced mixed tasks.

## Typical patterns to recognize
- Prefix/suffix optimization
- Sliding window with extra state
- Heap for top-k and process scheduling
- DFS over state space with memoization
- Binary search on answer with feasibility check
- Monotonic queue or stack for constrained windows

## Quick recall templates

### Greedy decision
```python
ans = []
for x in data:
    if condition(x):
        ans.append(x)
```

### Memoized DFS
```python
from functools import lru_cache

@lru_cache(None)
def solve(state):
    if base_case(state):
        return value
    return best(solve(next_state) for next_state in transitions(state))
```

### Binary search on answer
```python
lo, hi = low, high
while lo < hi:
    mid = (lo + hi) // 2
    if feasible(mid):
        hi = mid
    else:
        lo = mid + 1
```

### Heap-based best-choice processing
```python
import heapq

heap = []
for item in items:
    heapq.heappush(heap, item)
    if len(heap) > k:
        heapq.heappop(heap)
```

## Common mistakes
- Solving the wrong subproblem
- Mixing state dimensions without a clear definition
- Using greedy without a proof or feasibility check
- Overcomplicating the solution instead of reducing to a known pattern
- Ignoring edge cases in combined constraints

## Fast recall
- Requires “best” choice repeatedly? -> greedy or heap
- Requires repeated states? -> DP + memoization
- Requires order constraints? -> graph / topological sort
- Requires contiguous range optimization? -> sliding window / monotonic queue
- Requires feasibility over a numeric range? -> binary search on answer

## Interview mindset
- Mixed problems are usually a combination of a core pattern and one optimization trick.
- If you identify the pattern early, the rest is often just state management and careful edge-case handling.
- The goal is not to invent a new algorithm; it is to recognize which known pattern fits the constraints most naturally.
