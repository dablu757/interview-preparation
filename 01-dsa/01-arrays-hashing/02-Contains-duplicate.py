'''
217. Contains Duplicate

Given an integer array nums, return True if any value appears at least twice;
otherwise, return False.

Examples:
nums = [1, 2, 3, 1] -> True
nums = [1, 2, 3, 4] -> False
'''

from typing import List


# Hash set: Time O(n) | Extra space O(n)
class Solution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        seen = set()

        for number in nums:
            # If the number was seen earlier, it is a duplicate.
            if number in seen:
                return True

            seen.add(number)

        return False


# Alternative: Time O(n) | Extra space O(n)
# A set stores each unique value once, so its size is smaller when duplicates
# are present. This is concise, but the loop above is easier to explain in an
# interview because it can return immediately after finding a duplicate.
class SetLengthSolution:
    def containsDuplicate(self, nums: List[int]) -> bool:
        return len(nums) != len(set(nums))
