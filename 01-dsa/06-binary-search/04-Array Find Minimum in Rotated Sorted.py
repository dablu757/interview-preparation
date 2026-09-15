'''
4. Find Minimum in Rotated Sorted Array

Suppose an array of length n is sorted in ascending order, then rotated at some
pivot unknown to you beforehand. Find the minimum element of the array.

You may assume the array contains no duplicates.

Examples:
nums = [3,4,5,1,2]       -> 1
nums = [4,5,6,7,0,1,2]   -> 0
nums = [11,13,15,17]     -> 11
'''

from typing import List


class Solution:
    def findMin(self, nums: List[int]) -> int:
        """
        Binary Search on the rotated array.

        In a rotated sorted array, the minimum element lies in the portion where
        the array is "broken". We use the fact that the right half is sorted when
        the pivot is on the left.

        Time Complexity: O(log n)
        Space Complexity: O(1)
        """
        left, right = 0, len(nums) - 1

        while left < right:
            mid = left + (right - left) // 2

            if nums[mid] > nums[right]:
                left = mid + 1
            else:
                right = mid

        return nums[left]


'''
Explanation:

The array is sorted, but it has been rotated at some point.

Key observation:
- If `nums[mid] > nums[right]`, then the minimum must be in the right half,
  because the left half is still in the sorted order and the break happens
  somewhere after `mid`.
- If `nums[mid] <= nums[right]`, then the minimum is not in the right half,
  so we move `right` to `mid`.

This works because the array is rotated only once and has no duplicates.

Common mistake:
- Do NOT use `right = mid - 1` in the `else` case.
- Why? Because `mid` may still be the minimum element, and shrinking the
  search range that way can skip the answer.
- Correct version: `right = mid`.

Example:
nums = [4,5,6,7,0,1,2]

- mid = 3, nums[mid] = 7, nums[right] = 2
- Since 7 > 2, minimum is in the right half
- left becomes 4

- mid = 5, nums[mid] = 1, nums[right] = 2
- Since 1 <= 2, minimum is not in the right half
- right becomes 5

- left = 4, right = 5
- next mid = 4, nums[4] = 0
- return 0
'''


# Example usage
if __name__ == "__main__":
    sol = Solution()
    print(sol.findMin([3, 4, 5, 1, 2]))      # 1
    print(sol.findMin([4, 5, 6, 7, 0, 1, 2]))  # 0
    print(sol.findMin([11, 13, 15, 17]))      # 11
