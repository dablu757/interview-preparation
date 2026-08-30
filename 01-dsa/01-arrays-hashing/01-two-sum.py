'''
1. Two Sum

Given an integer array nums and an integer target, return the indices of the
two numbers that add up to target. Exactly one valid answer exists, and the
same element cannot be used twice.

Examples:
nums = [2, 7, 11, 15], target = 9  -> [0, 1]
nums = [3, 2, 4], target = 6       -> [1, 2]
nums = [3, 3], target = 6          -> [0, 1]
'''

from typing import List


# 1. Brute force: Time O(n^2) | Extra space O(1)
class BruteForceSolution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Try every pair of different indices.
        for left in range(len(nums)):
            for right in range(left + 1, len(nums)):
                if nums[left] + nums[right] == target:
                    return [left, right]

        return []


'''
Optimal idea: use a hash map to remember numbers already seen.

For the current number, calculate the complement we need:
    complement = target - number

If the complement is already in the map, its saved index and the current index
form the answer. Otherwise, save the current number for a future element.

Check before storing. This ensures a number cannot pair with itself at the same
index; for [3, 3], the first 3 is stored before the second 3 finds it.
'''


# 2. Hash map: Time O(n) | Extra space O(n)
class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}  # number -> its index

        for index, number in enumerate(nums):
            complement = target - number

            if complement in seen:
                return [seen[complement], index]

            seen[number] = index

        return []


'''
Two Sum interview variants

1. Unsorted array, return indices (this problem)
   - Use a hash map: number -> index.
   - Time O(n), space O(n).

2. Sorted array, return indices (Two Sum II)
   - Use two pointers, one at each end.
   - Sum too small: move left rightward. Sum too large: move right leftward.
   - Time O(n), space O(1).

3. Return every unique pair
   - Sort the array and use two pointers.
   - After finding a pair, move both pointers and skip duplicates.

Rule of thumb:
    Need original indices in an unsorted array? Hash map.
    Array sorted, or allowed to sort and need unique combinations? Two pointers.
'''


# Two Sum II (sorted input): Time O(n) | Extra space O(1)
class SortedTwoSumSolution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            total = numbers[left] + numbers[right]

            if total == target:
                # LeetCode Two Sum II uses 1-indexed answers.
                return [left + 1, right + 1]
            if total < target:
                left += 1
            else:
                right -= 1

        return []


'''
15. 3Sum

Return all unique triplets [nums[i], nums[j], nums[k]] whose sum is zero.

Pattern: sort -> fix one number -> solve Two Sum on the remaining suffix.
Skip duplicate fixed values and duplicate pointer values so each triplet appears
only once.
'''


# 3Sum: Time O(n^2) | Extra space O(1), excluding output and sorting space
class ThreeSumSolution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result: List[List[int]] = []

        for index in range(len(nums) - 2):
            # Same first value would generate the same triplets again.
            if index > 0 and nums[index] == nums[index - 1]:
                continue

            # Remaining values are at least nums[index], so no later triplet
            # can sum to zero once this smallest possible sum is positive.
            if nums[index] > 0:
                break

            left, right = index + 1, len(nums) - 1

            while left < right:
                total = nums[index] + nums[left] + nums[right]

                if total < 0:
                    left += 1
                elif total > 0:
                    right -= 1
                else:
                    result.append([nums[index], nums[left], nums[right]])
                    left += 1
                    right -= 1

                    # Skip duplicate second and third values.
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1

        return result


'''
18. 4Sum

Return all unique quadruplets that sum to target.

Pattern: sort -> fix two numbers -> solve Two Sum with two pointers.
This is the direct extension of 3Sum. At every level, skip duplicate values.
'''


# 4Sum: Time O(n^3) | Extra space O(1), excluding output and sorting space
class FourSumSolution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:
        nums.sort()
        result: List[List[int]] = []
        n = len(nums)

        for first in range(n - 3):
            if first > 0 and nums[first] == nums[first - 1]:
                continue

            for second in range(first + 1, n - 2):
                if second > first + 1 and nums[second] == nums[second - 1]:
                    continue

                left, right = second + 1, n - 1

                while left < right:
                    total = nums[first] + nums[second] + nums[left] + nums[right]

                    if total < target:
                        left += 1
                    elif total > target:
                        right -= 1
                    else:
                        result.append(
                            [nums[first], nums[second], nums[left], nums[right]]
                        )
                        left += 1
                        right -= 1

                        while left < right and nums[left] == nums[left - 1]:
                            left += 1
                        while left < right and nums[right] == nums[right + 1]:
                            right -= 1

        return result


'''
Interview explanation:
    Instead of checking every earlier number, use a hash map for O(1) average
    complement lookup. At each index, ask: "Have I already seen target - nums[i]?"

Memory hook:
    Current number + previously seen complement = target.

Common mistake:
    Store after checking. Storing first could incorrectly use the same element
    twice when number * 2 == target.

3Sum / 4Sum memory hook:
    Sort -> fix one (or two) values -> use two pointers -> skip duplicates.

General k-Sum pattern:
    Fix one value, recursively solve (k - 1)-Sum, and use Two Sum with two
    pointers as the base case. This costs O(n^(k - 1)) for fixed k.
'''
