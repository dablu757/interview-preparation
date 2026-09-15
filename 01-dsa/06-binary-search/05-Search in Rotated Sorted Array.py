'''
5. Search in Rotated Sorted Array

You are given a sorted array that has been rotated at an unknown pivot.
Find the index of a target value in the array, or return -1 if it is not present.

You may assume all elements are unique.

Examples:
nums = [4,5,6,7,0,1,2], target = 0   -> 4
nums = [4,5,6,7,0,1,2], target = 3   -> -1
nums = [1], target = 1                -> 0
'''

from typing import List


class Solution:
    def findingPivot(self, l, r, nums):
        while l < r:
            mid = (l + r) // 2
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        return l

    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l, r = 0, n - 1

        def findElement(l, r):
            while l <= r:
                mid = (l + r) // 2
                if nums[mid] == target:
                    return mid
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
            return -1

        pivot = self.findingPivot(0, n - 1, nums)

        if nums[pivot] == target:
            return pivot

        if pivot == 0:
            return findElement(0, n - 1)

        elif pivot > 0 and nums[0] <= target <= nums[pivot - 1]:
            return findElement(0, pivot - 1)
        else:
            return findElement(pivot + 1, n - 1)


'''
Explanation:

This is a binary search problem, but the array is rotated.

Key idea:
- At least one half of the array is always sorted.
- Decide which half is sorted by comparing `nums[left]` and `nums[mid]`.

Case 1: Left half is sorted
If `nums[left] <= nums[mid]`, then the left portion is sorted.
- If target lies between `nums[left]` and `nums[mid]`, move `right` left.
- Otherwise, move `left` right.

Case 2: Right half is sorted
If `nums[left] > nums[mid]`, then the right portion is sorted.
- If target lies between `nums[mid]` and `nums[right]`, move `left` right.
- Otherwise, move `right` left.

Why this works:
- Even though the array is rotated, one half remains ordered.
- That lets us apply binary search normally on the relevant side.

Example:
nums = [4,5,6,7,0,1,2], target = 0

- left = 0, right = 6, mid = 3, nums[mid] = 7
- left half is sorted: [4,5,6,7]
- target 0 is not in that range, so move left to 4

- mid = 5, nums[mid] = 1
- right half is sorted: [0,1,2]
- target 0 is in that range, so move left to 6

- mid = 6, nums[6] = 2
- target 0 is not in this range, so move right to 5

- mid = 5, nums[5] = 1
- target 0 is not in this range, so move right to 4

- left = 4, right = 4, mid = 4, nums[4] = 0
- return 4
'''


# Example usage
if __name__ == "__main__":
    sol = Solution()
    print(sol.search([4, 5, 6, 7, 0, 1, 2], 0))  # 4
    print(sol.search([4, 5, 6, 7, 0, 1, 2], 3))  # -1
    print(sol.search([1], 1))                    # 0
