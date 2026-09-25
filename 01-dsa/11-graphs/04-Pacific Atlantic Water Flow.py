'''
417. Pacific Atlantic Water Flow

Given an m x n matrix of non-negative integers heights, return a list of cells
that can flow to both the Pacific and Atlantic oceans.

A cell can move to its top, bottom, left, or right neighbors. Water can only flow
from a cell to a neighbor if the neighbor's height is <= the current cell's
height. The ocean is considered reachable if water can move from the cell to any
cell on the respective ocean boundary.

Example:
heights = [
  [1,2,2,3,5],
  [3,2,3,4,4],
  [2,4,5,3,1],
  [6,7,1,4,5],
  [5,1,1,2,4]
]
Output: [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
'''

from typing import List
from collections import deque


class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        """
        Optimal solution
        Time Complexity = O(mn)
        """
        n, m = len(heights), len(heights[0])

        directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
        pacific = set()
        atlantic = set()

        def dfs(r, c, visit):
            visit.add((r, c))
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
                if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in visit and heights[nr][nc] >= heights[r][c]:
                    dfs(nr, nc, visit)

        # Pacific ocean: row == 0 or col == 0
        for row in range(n):
            dfs(row, 0, pacific)

        for col in range(m):
            dfs(0, col, pacific)

        # Atlantic ocean: row == n - 1 or col == m - 1
        for row in range(n):
            dfs(row, m - 1, atlantic)

        for col in range(m):
            dfs(n - 1, col, atlantic)

        return [[r, c] for (r, c) in pacific & atlantic]


# Brute force idea kept for reference:
# Try every cell and check whether it can reach both oceans by DFS/BFS.
# Time Complexity = O(mn)^2 in the worst case.
#
# class BruteForceSolution:
#     def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
#         n, m = len(heights), len(heights[0])
#         directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
#
#         def is_touch_pacific(r, c, visited):
#             visited.add((r, c))
#             if r == 0 or c == 0:
#                 return True
#
#             for dr, dc in directions:
#                 nr, nc = r + dr, c + dc
#                 if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in visited and heights[nr][nc] <= heights[r][c]:
#                     if is_touch_pacific(nr, nc, visited):
#                         return True
#             return False
#
#         def is_touch_atlantic(r, c, visited):
#             visited.add((r, c))
#             if r == n - 1 or c == m - 1:
#                 return True
#
#             for dr, dc in directions:
#                 nr, nc = r + dr, c + dc
#                 if 0 <= nr < n and 0 <= nc < m and (nr, nc) not in visited and heights[nr][nc] <= heights[r][c]:
#                     if is_touch_atlantic(nr, nc, visited):
#                         return True
#             return False
#
#         ans = []
#         for i in range(n):
#             for j in range(m):
#                 p_visit = set()
#                 a_visit = set()
#                 if is_touch_pacific(i, j, p_visit) and is_touch_atlantic(i, j, a_visit):
#                     ans.append([i, j])
#
#         return ans


if __name__ == "__main__":
    example = [
        [1, 2, 2, 3, 5],
        [3, 2, 3, 4, 4],
        [2, 4, 5, 3, 1],
        [6, 7, 1, 4, 5],
        [5, 1, 1, 2, 4],
    ]

    expected = [[0, 4], [1, 3], [1, 4], [2, 2], [3, 0], [3, 1], [4, 0]]
    result = Solution().pacificAtlantic(example)

    assert sorted(result) == sorted(expected), f"expected {expected}, got {result}"
    print("All Pacific Atlantic Water Flow tests passed.")
