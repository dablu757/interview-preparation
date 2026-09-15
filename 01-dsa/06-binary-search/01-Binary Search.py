'''
1. Binary Search

Given a sorted array of integers nums and a target integer, return the index of
`target` if it exists in the array. Otherwise, return -1.

Examples:
nums = [1, 3, 5, 7, 9], target = 5   -> 2
nums = [1, 3, 5, 7, 9], target = 6   -> -1
nums = [2, 2, 2, 2], target = 2       -> any valid index is acceptable
'''

from typing import List


class Solution:
    def search(self, nums: List[int], target: int) -> int:
        """
        Binary Search (iterative)

        Since the array is sorted, we can eliminate half the search space each
        time based on whether the target is smaller or larger than the middle element.

        Time Complexity: O(log n)
        Space Complexity: O(1)
        """
        left, right = 0, len(nums) - 1

        while left <= right:
            mid = left + (right - left) // 2

            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return -1


'''
Explanation:

Binary search works only on sorted arrays. The main idea is:

1. Pick the middle index `mid`.
2. Compare `nums[mid]` with `target`.
3. If they are equal, return `mid`.
4. If `target` is greater than `nums[mid]`, search the right half.
5. If `target` is smaller than `nums[mid]`, search the left half.
6. Repeat until the search space is empty.

Why this is efficient:
- Each step removes half of the remaining elements.
- So the number of comparisons becomes logarithmic, i.e., O(log n).

Common interview tip:
- Always define the search boundaries carefully.
- Use `left <= right` when you want to keep searching until the range is empty.
- Use `left < right` in some variants where the loop ends differently.

For example, with nums = [1, 3, 5, 7, 9] and target = 5:
- left = 0, right = 4, mid = 2, nums[2] = 5 -> found

Edge cases to remember:
- Empty array
- Single element array
- Target smaller than all elements
- Target larger than all elements
- Duplicate values in the array
'''


# Example usage
if __name__ == "__main__":
    sol = Solution()
    print(sol.search([1, 3, 5, 7, 9], 5))  # 2
    print(sol.search([1, 3, 5, 7, 9], 6))  # -1
