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
Why greedy works:
At every index, keep `farthest`, the farthest position reachable from all
positions seen so far.

- If index > farthest, we cannot even stand on this index, so the last index
  is unreachable.
- Otherwise, update farthest with index + nums[index].
- If farthest reaches the last index, return True.

We do not need to remember every jump path. Reaching farther is always at
least as good as reaching less far, so only the farthest reachable position
matters.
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
