'''
55. Jump Game

You are given an integer array nums. You start at index 0, and nums[i] is the
maximum distance you can jump forward from index i. Return True if you can
reach the last index; otherwise return False.

Example:
nums = [2, 3, 1, 1, 4] -> True
nums = [3, 2, 1, 0, 4] -> False

Learning path:
1. Brute force: try every possible jump.
2. Memoization: avoid solving the same index repeatedly.
3. Greedy: track the farthest index reachable so far.
'''

from functools import lru_cache
from typing import List


# 1. Brute force: Time O(2^n) | Extra space O(n) for recursion
class BruteForceSolution:
    def canJump(self, nums: List[int]) -> bool:
        def can_reach(index: int) -> bool:
            # Reached or passed the final index.
            if index >= len(nums) - 1:
                return True

            # Try every jump possible from this index.
            for jump in range(1, nums[index] + 1):
                if can_reach(index + jump):
                    return True

            return False

        return can_reach(0)


# 2. Memoization: Time O(n^2) | Extra space O(n)
class MemoizedSolution:
    def canJump(self, nums: List[int]) -> bool:
        @lru_cache(maxsize=None)
        def can_reach(index: int) -> bool:
            if index >= len(nums) - 1:
                return True

            for jump in range(1, nums[index] + 1):
                if can_reach(index + jump):
                    return True

            return False

        return can_reach(0)


'''
Interview Explanation (1 Minute)

The key observation is that I don't need to track every possible jump path. 
I only need to know the farthest index I can reach so far.

I maintain a variable farthest which represents the maximum reachable index from all 
positions processed until now.

While traversing the array:

If the current index is greater than farthest, it means I cannot even reach this position, 
so reaching the end is impossible and I return False.

Otherwise, I update farthest as:
    farthest = max(farthest, index + nums[index])

This extends my reachable range.

If farthest reaches or crosses the last index, I return True.

The greedy choice works because reaching a farther position is always better 
than reaching a nearer position. Therefore, 
instead of storing all possible paths, I only keep track of the farthest reachable index.

Time Complexity: O(n)

Space Complexity: O(1)
'''


# 3. Optimal greedy: Time O(n) | Extra space O(1)
class Solution:
    def canJump(self, nums: List[int]) -> bool:
        farthest = 0

        for index, jump_length in enumerate(nums):
            # This index cannot be reached from any earlier position.
            if index > farthest:
                return False

            farthest = max(farthest, index + jump_length)

            if farthest >= len(nums) - 1:
                return True

        return True
