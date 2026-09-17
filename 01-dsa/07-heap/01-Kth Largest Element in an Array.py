'''
1. Kth Largest Element in an Array

Given an integer array nums and an integer k, return the kth largest element
in the array.

Note: You may assume k is valid (1 <= k <= nums.length).

Examples:
nums = [3, 2, 1, 5, 6, 4], k = 2   -> 5
nums = [3, 2, 3, 1, 2, 4, 5, 5, 6], k = 4   -> 4
'''

from typing import List
import heapq


# Brute force: sort and pick the kth largest
class BruteForceSolution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        nums.sort()
        return nums[-k]


# Optimal: use a min-heap of size k
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        min_heap = []

        for num in nums:
            heapq.heappush(min_heap, num)
            if len(min_heap) > k:
                heapq.heappop(min_heap)

        return min_heap[0]


'''
Explanation:

Brute force idea:
- Sort the array in ascending order.
- The kth largest element is at index `len(nums) - k`.
- Time: O(n log n)
- Space: O(1) extra (ignoring sort)

Optimal idea:
- Keep only the k largest elements in a min-heap.
- The root of a min-heap is the smallest element among those k values.
- When a new number arrives:
    - push it into the heap
    - if heap size becomes greater than k, remove the smallest element
- At the end, the heap contains the k largest elements, and the root is the
  kth largest element.

Why this works:
- The heap always stores the current top k largest numbers seen so far.
- Any number smaller than the heap root is not needed for the answer.
- The root is the smallest among the k largest, which is exactly the kth largest.

Example:
nums = [3, 2, 1, 5, 6, 4], k = 2

Process:
- [3] -> heap = [3]
- [3, 2] -> heap = [2, 3]
- [3, 2, 1] -> heap = [1, 3, 2]
- push 5 -> heap = [1, 2, 3, 5], pop 1 -> [2, 3, 5]
- push 6 -> heap = [2, 3, 5, 6], pop 2 -> [3, 5, 6]
- push 4 -> heap = [3, 4, 5, 6], pop 3 -> [4, 5, 6]

Final heap root = 4
But the kth largest element is 5.

Let's use the correct process carefully:

Actual heap after keeping size 2:
- [3] -> [3]
- [3, 2] -> [2, 3]
- [3, 2, 1] -> heap size 3 -> pop 1 -> [2, 3]
- push 5 -> [2, 3, 5] -> pop 2 -> [3, 5]
- push 6 -> [3, 5, 6] -> pop 3 -> [5, 6]
- push 4 -> [4, 5, 6] -> pop 4 -> [5, 6]

Now the heap root is 5, which is the kth largest.

Time Complexity: O(n log k)
Space Complexity: O(k)
'''


# Example usage
if __name__ == "__main__":
    sol = Solution()
    print(sol.findKthLargest([3, 2, 1, 5, 6, 4], 2))  # 5
    print(sol.findKthLargest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4))  # 4
