'''
90. Subsets II

Given an integer array nums that may contain duplicates, return all possible
subsets (the power set). Do not return duplicate subsets.

Example:
nums = [1, 2, 2]
Output = [[], [1], [2], [1, 2], [2, 2], [1, 2, 2]]

The difference from Subsets I:
Duplicates in nums can create the same subset through different paths. Sort
the input, then skip an equal value only when it is another choice at the SAME
recursion depth.
'''

from typing import List


# 1. Optimal take/not-take backtracking: Time O(n * 2^n) | Extra space O(n), excluding output
class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        res = []

        def subset(index: int, curr: List[int]) -> None:
            if index >= n:
                res.append(curr[:])
                return

            # Include nums[index].
            curr.append(nums[index])
            subset(index + 1, curr)
            curr.pop()

            # Skip every duplicate before exploring the exclude branch.
            while index + 1 < n and nums[index] == nums[index + 1]:
                index += 1
            subset(index + 1, curr)

        subset(0, [])
        return res


# 2. Brute force: Time O(n * 2^n) | Extra space O(n * 2^n)
class BruteForceSolution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        unique_subsets = set()
        subset_count = 1 << len(nums)

        # Every bitmask creates a subset; a set removes duplicate subsets.
        for mask in range(subset_count):
            subset = []

            for index in range(len(nums)):
                if mask & (1 << index):
                    subset.append(nums[index])

            # Sorting makes equal subsets have the same representation.
            unique_subsets.add(tuple(sorted(subset)))

        return [list(subset) for subset in unique_subsets]


'''
Optimal backtracking rule:

    if index > start and nums[index] == nums[index - 1]:
        continue

`index > start` means this duplicate is competing with the previous duplicate
for the same position in the current subset, so skip it.

Do NOT skip when index == start. That value can extend the current path and is
needed for valid subsets such as [2, 2].

For nums = [1, 2, 2]:
- At the first level, choose the first 2 and skip the second 2 as a duplicate
  starting choice.
- After choosing the first 2, the next recursive level may choose the second
  2, producing [2, 2].

Backtracking pattern:
    add current subset -> choose -> recurse -> undo
'''


# 3. Loop-style backtracking: Time O(n * 2^n) | Extra space O(n), excluding output
class LoopBacktrackingSolution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        path = []

        def backtrack(start: int) -> None:
            # Every partial path is a valid subset.
            result.append(path[:])

            for index in range(start, len(nums)):
                # Skip duplicate choices only at the same recursion depth.
                if index > start and nums[index] == nums[index - 1]:
                    continue

                path.append(nums[index])
                backtrack(index + 1)
                path.pop()

        backtrack(0)
        return result
