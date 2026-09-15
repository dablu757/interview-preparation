'''
2. Search a 2D Matrix

Write an efficient algorithm that searches for a target value in a matrix.
The matrix has the following properties:
- Each row is sorted in ascending order from left to right.
- The first element of each row is greater than the last element of the
  previous row.
- The entire matrix is sorted in ascending order when viewed as a whole.

Return True if target exists in the matrix, otherwise return False.

Examples:
matrix = [
    [1, 3, 5, 7],
    [10, 11, 16, 20],
    [23, 30, 34, 60]
]

target = 3   -> True

target = 13  -> False

target = 60  -> True
'''

from typing import List


class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        """
        Binary Search on the flattened matrix.

        The matrix is conceptually a single sorted list of length rows * cols.
        We use binary search on that virtual list and map each middle index back
        to row/column coordinates using divmod.

        Time Complexity: O(log(m * n))
        Space Complexity: O(1)
        """
        if not matrix or not matrix[0]:
            return False

        rows, cols = len(matrix), len(matrix[0])
        left, right = 0, rows * cols - 1

        while left <= right:
            mid = left + (right - left) // 2

            row = mid // cols
            col = mid % cols
            # row, col = divmod(mid, cols)
            
            value = matrix[row][col]

            if value == target:
                return True
            elif value < target:
                left = mid + 1
            else:
                right = mid - 1

        return False


'''
Explanation:

Even though the matrix is 2D, it behaves like one sorted array.

1. Treat the matrix as a single sorted list of length rows * cols.
2. Run binary search on that list.
3. Use `mid` to locate the exact row and column:
   - `row, col = divmod(mid, cols)`
4. Compare the value at that position with `target`.
5. If the value is too small, move the left pointer right.
6. If the value is too large, move the right pointer left.

Why this is efficient:
- Every step eliminates half of the remaining elements.
- So the search runs in O(log(m * n)) time.

Interview tips:
- This is a classic binary search problem disguised as a 2D structure.
- The trick is to convert the 2D index into a 1D index.
- Be careful with `divmod` and the matrix dimensions.

Example walk-through:
matrix = [
    [1, 3, 5, 7],
    [10, 11, 16, 20],
    [23, 30, 34, 60]
]

For target = 16:
- `mid` points to row 1, col 2
- `matrix[1][2] = 16`
- Return True
'''


# Example usage
if __name__ == "__main__":
    sol = Solution()
    matrix = [
        [1, 3, 5, 7],
        [10, 11, 16, 20],
        [23, 30, 34, 60],
    ]
    print(sol.searchMatrix(matrix, 3))   # True
    print(sol.searchMatrix(matrix, 13))  # False
    print(sol.searchMatrix(matrix, 60))  # True
