'''
3. K Closest Points to Origin

Given an array of points where each point is a pair of integers (x, y), and an
integer k, return the k closest points to the origin (0, 0).

The distance between a point and the origin is computed as:
    distance = x^2 + y^2

Return the points in any order.

Example:
points = [[1, 3], [-2, 2]], k = 1 -> [[-2, 2]]
points = [[3, 3], [5, -1], [-2, 4]], k = 2 -> [[3, 3], [-2, 4]]
'''

from typing import List
import heapq


# Brute force: compute all distances and sort by distance
class BruteForceSolution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        dist = [(x * x + y * y, [x, y]) for x, y in points]
        dist.sort(key=lambda item: item[0])
        return [p for _, p in dist[:k]]


# Your idea, corrected: keep only the k closest points in a heap of negatives
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        heap = []

        for x, y in points:
            dist = x * x + y * y
            heapq.heappush(heap, (-dist, x, y))

            if len(heap) > k:
                heapq.heappop(heap)

        return [[x, y] for _, x, y in heap]


'''
Explanation:

Brute force idea:
- For every point, compute squared distance from the origin.
- Sort all points by their distance.
- Take the first k points.

Time Complexity: O(n log n)
Space Complexity: O(n)

Optimal idea:
- Keep only the k closest points in a heap.
- Since Python's heap is a min-heap, we store negative distances so that the
  largest distance becomes the root.
- For each point:
    - push the point with its negative distance
    - if heap size becomes greater than k, remove the farthest point

Why this works:
- The heap root represents the current worst among the selected k points.
- If a new point is closer than this worst point, it should replace it.
- So, the heap always stores the k closest points seen so far.

Important mistake in your earlier version:
- You wrote: dist = dist ** 2
- This is wrong because the distance is x^2 + y^2, not (x^2 + y^2)^2.

Time Complexity: O(n log k)
Space Complexity: O(k)
'''


# Example usage
if __name__ == "__main__":
    sol = Solution()
    print(sol.kClosest([[1, 3], [-2, 2]], 1))
    print(sol.kClosest([[3, 3], [5, -1], [-2, 4]], 2))
