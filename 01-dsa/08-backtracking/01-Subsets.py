'''
78. Subsets

Given an integer array nums of unique elements, return every possible subset
(the power set). The answer may be returned in any order.

Example:
nums = [1, 2, 3]
Output = [[], [1], [2], [3], [1, 2], [1, 3], [2, 3], [1, 2, 3]]

Key idea:
For every number, make exactly one decision: include it or exclude it.
With n numbers, there are 2^n possible decisions/subsets.

Important: no solution can do better than O(n * 2^n) overall because there
are 2^n subsets and copying them into the answer costs up to O(n) each.
'''

from typing import List


# 1. Brute force (bitmask enumeration): Time O(n * 2^n) | Extra space O(n * 2^n)
class BruteForceSolution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset_count = 1 << len(nums)  # 2^n

        # Each bitmask represents one subset.
        for mask in range(subset_count):
            subset = []

            for index in range(len(nums)):
                # If bit `index` is 1, include nums[index].
                if mask & (1 << index):
                    subset.append(nums[index])

            result.append(subset)

        return result


'''
Why backtracking is the interview-friendly solution:

At index i, there are two choices:
    1. Include nums[i]
    2. Exclude nums[i]

The recursion tree has 2^n leaves. Every root-to-leaf path is one subset.

Backtracking template:
    choose -> recurse -> unchoose

`path` is mutable, so append a copy with `path[:]`. Appending `path` directly
would store multiple references to the same list, and later backtracking would
change every saved subset.
'''


# 2. Optimal backtracking: Time O(n * 2^n) | Extra space O(n) excluding output
class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        res = []
        n = len(nums)

        def helper(index: int, curr: List[int]) -> None:
            # All include/exclude decisions are made: save this subset.
            if index >= n:
                res.append(curr[:])
                return

            # Choice 1: include nums[index].
            curr.append(nums[index])
            helper(index + 1, curr)
            curr.pop()  # undo the choice before exploring the next branch

            # Choice 2: exclude nums[index].
            helper(index + 1, curr)

        helper(0, [])
        return res


# 3. Iterative build-up: Time O(n * 2^n) | Extra space O(n * 2^n)
class IterativeSolution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = [[]]

        for number in nums:
            # Add `number` to every subset already created.
            result += [subset + [number] for subset in result]

        return result
