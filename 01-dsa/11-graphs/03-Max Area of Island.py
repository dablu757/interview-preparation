'''
695. Max Area of Island

You are given a grid of 0s and 1s. A land cell is a cell whose value is 1.
A connected component of land is called an island.

Return the maximum area of an island in grid. If there is no land, return 0.
'''


class Solution:
    def maxAreaOfIsland(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])

        ans = 0
        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]

        def dfs(row, col):
            grid[row][col] = 0
            area = 1

            for dr, dc in directions:
                nr, nc = row + dr, col + dc
                if 0 <= nr < n and 0 <= nc < m and grid[nr][nc] == 1:
                    area += dfs(nr, nc)

            return area

        for r in range(n):
            for c in range(m):
                if grid[r][c] == 1:
                    ans = max(ans, dfs(r, c))

        return ans
