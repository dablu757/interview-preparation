'''
1. Number of Islands

Given an m x n binary grid where '1' represents land and '0' represents water,
return the number of islands.

An island is formed by connecting adjacent land cells horizontally or vertically.

Examples:
grid = [
    ["1", "1", "1", "1", "0"],
    ["1", "1", "0", "1", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "0", "1", "1"],
]
-> 2

grid = [
    ["1", "1", "0", "0", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "1", "0", "0"],
    ["0", "0", "0", "1", "1"],
]
-> 3
'''

from typing import List


class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        if not grid or not grid[0]:
            return 0

        rows = len(grid)
        cols = len(grid[0])
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
        island_count = 0

        def is_valid(r: int, c: int) -> bool:
            return 0 <= r < rows and 0 <= c < cols and grid[r][c] == "1"

        def dfs(row: int, col: int) -> None:
            grid[row][col] = "0"

            for dr, dc in directions:
                next_r = row + dr
                next_c = col + dc
                if is_valid(next_r, next_c):
                    dfs(next_r, next_c)

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "1":
                    island_count += 1
                    dfs(r, c)

        return island_count


if __name__ == "__main__":
    test_cases = [
        (
            [
                ["1", "1", "1", "1", "0"],
                ["1", "1", "0", "1", "0"],
                ["1", "1", "0", "0", "0"],
                ["0", "0", "0", "1", "1"],
            ],
            2,
        ),
        (
            [
                ["1", "1", "0", "0", "0"],
                ["1", "1", "0", "0", "0"],
                ["0", "0", "1", "0", "0"],
                ["0", "0", "0", "1", "1"],
            ],
            3,
        ),
        ([[]], 0),
        ([['0']], 0),
        ([['1']], 1),
    ]

    for index, (grid, expected) in enumerate(test_cases, start=1):
        result = Solution().numIslands(grid)
        assert result == expected, (
            f"case {index} failed: expected {expected}, got {result}"
        )

    print("All Number of Islands tests passed.")
