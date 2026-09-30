"""
62. Unique Paths

A robot starts at the top-left corner of an m-by-n grid and can move only down
or right. Return the number of distinct paths to the bottom-right corner.

Examples:
m = 3, n = 7 -> 28
m = 3, n = 2 -> 3
"""

from functools import lru_cache


"""
Recursive + memoization:
From each cell, the robot can move down or right. The destination contributes
one completed path; cells outside the grid contribute none. Cache each cell's
result so every position is evaluated once.

Time: O(m * n)
Space: O(m * n) for the cache and recursion stack.
"""


class MemoizedSolution:
	def uniquePaths(self, m: int, n: int) -> int:
		@lru_cache(maxsize=None)
		def count_from(row: int, column: int) -> int:
			if row >= m or column >= n:
				return 0
			if row == m - 1 and column == n - 1:
				return 1

			return count_from(row + 1, column) + count_from(row, column + 1)

		return count_from(0, 0)


"""
Tabulation:
Let paths[column] be the number of ways to reach that column in the current
row. The updated value is paths from above plus paths from the left. The first
row and first column each have exactly one path.

Time: O(m * n)
Space: O(n)
"""


class Solution:
	def uniquePaths(self, m: int, n: int) -> int:
		if m <= 0 or n <= 0:
			return 0

		paths = [1] * n
		for _ in range(1, m):
			for column in range(1, n):
				paths[column] += paths[column - 1]

		return paths[-1]
