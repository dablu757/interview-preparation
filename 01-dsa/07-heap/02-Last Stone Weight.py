'''
2. Last Stone Weight

We have a collection of stones, each with a positive integer weight.

In each turn, we choose the two heaviest stones and smash them together.
- If the stones have the same weight, both are destroyed.
- Otherwise, the heavier stone loses weight equal to the lighter stone's weight,
  and the result is a new stone with the difference in weight.

Return the weight of the last remaining stone. If there are no stones left,
return 0.

Example:
stones = [2, 7, 4, 1, 8, 1] -> 1
stones = [1] -> 1
'''

from typing import List
import heapq


# Brute force: repeatedly sort and pick the two largest stones
class BruteForceSolution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        arr = stones[:]

        while len(arr) > 1:
            arr.sort(reverse=True)
            a, b = arr[0], arr[1]
            if a == b:
                arr = arr[2:]
            else:
                arr = [a - b] + arr[2:]

        return arr[0] if arr else 0


# Optimal: use a max-heap so the heaviest stones are always available
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        max_heap = [-stone for stone in stones]
        heapq.heapify(max_heap)

        while len(max_heap) > 1:
            first = -heapq.heappop(max_heap)
            second = -heapq.heappop(max_heap)

            if first != second:
                heapq.heappush(max_heap, -(first - second))

        return -max_heap[0] if max_heap else 0


'''
Explanation:

Brute force idea:
- Each step, sort the stones in descending order.
- Take the two biggest stones.
- If they are equal, remove both.
- Otherwise, replace them with their difference.
- Repeat until one or zero stones remain.

Time Complexity: O(n^2 log n) in the worst case because sorting is repeated.
Space Complexity: O(n)

Optimal idea:
- Use a max-heap to always access the heaviest stones quickly.
- The heap lets us remove the two largest stones in O(log n) time.
- After smashing, push the resulting stone back if it is non-zero.

Why this works:
- The heap always stores the current set of stones.
- Each operation only needs the two largest values, which the max-heap gives us.
- Repeating this process until the heap size is 0 or 1 produces the correct final result.

Time Complexity: O(n log n)
Space Complexity: O(n)
'''


# Example usage
if __name__ == "__main__":
    sol = Solution()
    print(sol.lastStoneWeight([2, 7, 4, 1, 8, 1]))  # 1
    print(sol.lastStoneWeight([1]))  # 1
