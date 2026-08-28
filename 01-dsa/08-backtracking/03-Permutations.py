'''
46. Permutations

Given an array nums of DISTINCT integers, return all possible permutations.
The answer may be returned in any order.

Example:
nums = [1, 2, 3]
Output = [[1, 2, 3], [1, 3, 2], [2, 1, 3],
          [2, 3, 1], [3, 1, 2], [3, 2, 1]]

Key idea:
At each position, choose one number that has not been used yet. There are n!
permutations, so O(n * n!) is unavoidable when returning every permutation.
'''

from itertools import permutations
from typing import List


# 1. Brute force (library enumeration): Time O(n * n!) | Extra space O(n * n!)
class BruteForceSolution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        return [list(order) for order in permutations(nums)]


'''
Optimal backtracking: fill one position at a time.

At `index`, swap each remaining number into `nums[index]`, recurse to fill the
next position, then swap back. The swap-back is the undo step: it restores the
array before trying the next possible value for that position.
'''


# 2. Optimal backtracking: Time O(n * n!) | Extra space O(n), excluding output
class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res = []

        def getPermute(index: int) -> None:
            # Base case: every position is fixed, so save this permutation.
            if index == len(nums):
                res.append(nums[:])
                return

            # Try every remaining number at position `index`.
            for i in range(index, len(nums)):
                # Choose: put nums[i] into the current position.
                nums[index], nums[i] = nums[i], nums[index]

                # Explore: fill the next position.
                getPermute(index + 1)

                # Undo: restore nums before trying the next number.
                nums[i], nums[index] = nums[index], nums[i]

        getPermute(0)
        return res



'''
Alternative: use a path and a `used` array.

For each next position, choose any number that has not already been added to
the path. Remove it and mark it unused after recursion.
'''


# 3. Used-array backtracking: Time O(n * n!) | Extra space O(n), excluding output
class UsedArraySolution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        result = []
        path = []
        used = [False] * len(nums)

        def backtrack() -> None:
            if len(path) == len(nums):
                result.append(path[:])
                return

            for index, number in enumerate(nums):
                if used[index]:
                    continue

                used[index] = True
                path.append(number)

                backtrack()

                path.pop()
                used[index] = False

        backtrack()
        return result
