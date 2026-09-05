'''
347. Top K Frequent Elements

Given an integer array nums and an integer k, return the k most frequent
elements. The answer may be returned in any order.

Examples:
nums = [1, 1, 1, 2, 2, 3], k = 2 -> [1, 2]
nums = [1], k = 1                 -> [1]
'''

import heapq
from collections import Counter
from typing import List



# Min heap: Time O(n + m log k) | Extra space O(m + k)
class HeapSolution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = Counter(nums)
        heap = []  # (frequency, number); smallest frequency stays at the top

        for number, count in frequency.items():
            heapq.heappush(heap, (count, number))

            # Keep only the k most frequent numbers seen so far.
            if len(heap) > k:
                heapq.heappop(heap)

        return [number for _, number in heap]



# Count + sort: Time O(n + m log m) | Extra space O(m)
# m = number of unique elements
class SortingSolution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = Counter(nums)

        # Sort unique numbers by frequency, from largest to smallest.
        ordered_numbers = sorted(
            frequency,
            key=lambda number: frequency[number],
            reverse=True,
        )

        return ordered_numbers[:k]


# Bucket sort: Time O(n) | Extra space O(n)
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = Counter(nums)

        # A number can occur at most len(nums) times. Bucket index = count.
        buckets: List[List[int]] = [[] for _ in range(len(nums) + 1)]

        for number, count in frequency.items():
            buckets[count].append(number)

        result: List[int] = []

        # Visit the highest frequencies first until k elements are collected.
        for count in range(len(buckets) - 1, 0, -1):
            for number in buckets[count]:
                result.append(number)

                if len(result) == k:
                    return result

        return result

