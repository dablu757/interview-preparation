# Heap Cheat Sheet

Quick revision guide for heap questions in this folder.

## Core Patterns

### 1) Kth Largest Element in an Array
- Use a min-heap of size `k`
- Push all numbers into heap
- If heap size exceeds `k`, pop the smallest element
- Final heap root is the kth largest element
- Typical complexity: `O(n log k)`

### 2) Last Stone Weight
- Use a max-heap to always access the heaviest stones
- Pop the two largest stones
- If they are equal, remove both
- Otherwise, push back the difference
- Final heap root is the last remaining weight
- Typical complexity: `O(n log n)`

### 3) K Closest Points to Origin
- Compute squared distance: `x*x + y*y`
- Keep a max-heap of size `k`
- The heap root is the current farthest among the closest points
- If a new point is closer, replace the farthest one
- Typical complexity: `O(n log k)`

### 4) Task Scheduler
- Count task frequencies
- Use a max-heap of counts
- Always run the most frequent task first
- After each execution, reduce count and push back if still remaining
- Add idle time when cooldown blocks repetition
- Typical complexity: `O(n log k)`

### 5) Find Median from Data Stream
- Maintain two heaps:
  - lower half: max-heap
  - upper half: min-heap
- Keep sizes balanced
- If odd count, median is top of larger heap
- If even count, median is average of both heap tops
- Typical complexity: `O(log n)` for insertion, `O(1)` for median lookup

## Heap Rules to Remember
- Use a min-heap when you need the smallest item fast
- Use a max-heap when you need the largest item fast
- For Python, use negative values to simulate a max-heap with `heapq`
- Keep heap size bounded when only top `k` elements matter

## Common Mistakes
- Forgetting to use negative values for max-heap simulation
- Not rebalancing heaps after insertions
- Confusing `log n` with `log k`
- Using squared distance incorrectly (`(x^2 + y^2)^2` is wrong)
- Forgetting to handle idle time in cooldown problems

## Fast Recall Template
- Need top `k` elements? -> heap of size `k`
- Need frequent task scheduling with cooldown? -> max-heap + greedy timing
- Need median of stream? -> two heaps
- Need farthest/closest within a set? -> heap with custom comparison

## Most Important Patterns
1. Top-k with bounded heap size
2. Max-heap/min-heap simulation in Python
3. Greedy choice using heap priority
4. Two-heap partition for running median

## Revision Notes
- Heap questions are mostly about choosing the best candidate efficiently.
- The key is always the priority: what should be at the root?
- A heap helps when you need “largest”, “smallest”, or “best remaining candidate” repeatedly.

## Problem List
- [01-Kth Largest Element in an Array.py](01-Kth%20Largest%20Element%20in%20an%20Array.py)
- [02-Last Stone Weight.py](02-Last%20Stone%20Weight.py)
- [03-K Closest Points to Origin.py](03-K%20Closest%20Points%20to%20Origin.py)
- [04-Task Scheduler.py](04-Task%20Scheduler.py)
- [05-Find Median from Data Stream.py](05-Find%20Median%20from%20Data%20Stream.py)
