'''
994. Rotting Oranges

You are given an m x n grid where:
- 0 means empty cell
- 1 means fresh orange
- 2 means rotten orange

Every minute, any fresh orange that is 4-directionally adjacent to a rotten
orange becomes rotten.

Return the minimum number of minutes until no cell has a fresh orange.
If this is impossible, return -1.

Example:
[[2,1,1],[1,1,0],[0,1,1]] -> 4
'''

from typing import List
from collections import deque


# Idea:
# Start a BFS from every rotten orange at time 0. Every time a fresh orange is
# adjacent to a rotten one, it becomes rotten at the next minute.
#
# This is a multi-source BFS: the queue initially contains all rotten oranges,
# and each level represents one minute of spreading.
#
# We also count how many fresh oranges exist. If none exist at the start, answer
# is 0. After BFS finishes, if any fresh orange is still left, then it can never
# rot and the answer is -1.
#
# Time complexity: O(rows * cols)
# Space complexity: O(rows * cols)
class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows, cols = len(grid), len(grid[0])
        queue = deque()
        fresh_count = 0

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r, c, 0))
                elif grid[r][c] == 1:
                    fresh_count += 1

        if fresh_count == 0:
            return 0

        minutes = 0
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while queue:
            r, c, minute = queue.popleft()
            minutes = max(minutes, minute)

            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                    grid[nr][nc] = 2
                    queue.append((nr, nc, minute + 1))

        # If any fresh oranges remain, impossible to rot all.
        for row in grid:
            if 1 in row:
                return -1

        return minutes


if __name__ == "__main__":
    test_cases = [
        ([[2, 1, 1], [1, 1, 0], [0, 1, 1]], 4),
        ([[2, 2]], 0),
        ([[0, 2]], 0),
        ([[1]], -1),
        ([[0]], 0),
        ([[2, 1, 1], [1, 1, 1], [0, 1, 2]], 2),
    ]

    for index, (grid, expected) in enumerate(test_cases, start=1):
        result = Solution().orangesRotting(grid)
        assert result == expected, (
            f"case {index} failed: expected {expected}, got {result}"
        )

    print("All Rotting Oranges tests passed.")
