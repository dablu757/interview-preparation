'''
130. Surrounded Regions

Given an m x n matrix board containing 'X' and 'O', capture all regions
surrounded by 'X'.

A region is captured by flipping all 'O's into 'X' in that region, except the
ones connected to the border and therefore not surrounded.

Example:
board = [
  ["X","X","X","X"],
  ["X","O","O","X"],
  ["X","X","O","X"],
  ["X","O","X","X"]
]

Output:
[
  ["X","X","X","X"],
  ["X","X","X","X"],
  ["X","X","X","X"],
  ["X","O","X","X"]
]
'''

from typing import List
from collections import deque


# Idea:
# Any 'O' connected to the border cannot be surrounded, so it must stay as 'O'.
# We start BFS from every border 'O' cell, mark all reachable 'O' cells as safe,
# and temporarily replace them with 'T'. After traversal, every remaining 'O'
# is trapped by 'X' on all sides and should be flipped to 'X'. Finally, we restore
# the temporary 'T' cells back to 'O'.
#
# Time complexity: O(rows * cols)
# Space complexity: O(rows * cols)
class MySolution:
    def solve(self, board: List[List[str]]) -> None:
        n, m = len(board), len(board[0])
        visited = set()
        q = deque()

        for r in range(n):
            for c in range(m):
                if (r == 0 or r == n - 1 or c == 0 or c == m - 1) and board[r][c] == 'O':
                    q.append((r, c))
                    visited.add((r, c))
                    board[r][c] = 'T'

        direction = [(-1, 0), (1, 0), (0, -1), (0, 1)]

        while q:
            r, c = q.popleft()
            for dr, dc in direction:
                nr, nc = r + dr, c + dc

                if 0 <= nr < n and 0 <= nc < m and board[nr][nc] == 'O' and (nr, nc) not in visited:
                    q.append((nr, nc))
                    visited.add((nr, nc))
                    board[nr][nc] = 'T'

        for r in range(n):
            for c in range(m):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == 'T':
                    board[r][c] = 'O'


class Solution:
    def solve(self, board: List[List[str]]) -> None:
        if not board or not board[0]:
            return

        rows, cols = len(board), len(board[0])
        queue = deque()

        # Mark all border 'O' cells as safe and add them to queue.
        for r in range(rows):
            if board[r][0] == 'O':
                queue.append((r, 0))
                board[r][0] = '#'
            if board[r][cols - 1] == 'O':
                queue.append((r, cols - 1))
                board[r][cols - 1] = '#'

        for c in range(cols):
            if board[0][c] == 'O':
                queue.append((0, c))
                board[0][c] = '#'
            if board[rows - 1][c] == 'O':
                queue.append((rows - 1, c))
                board[rows - 1][c] = '#'

        while queue:
            r, c = queue.popleft()

            for dr, dc in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                nr, nc = r + dr, c + dc
                if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] == 'O':
                    board[nr][nc] = '#'
                    queue.append((nr, nc))

        # Convert trapped 'O' regions to 'X', keep safe ones as 'O'.
        for r in range(rows):
            for c in range(cols):
                if board[r][c] == 'O':
                    board[r][c] = 'X'
                elif board[r][c] == '#':
                    board[r][c] = 'O'


if __name__ == "__main__":
    board = [
        ["X", "X", "X", "X"],
        ["X", "O", "O", "X"],
        ["X", "X", "O", "X"],
        ["X", "O", "X", "X"],
    ]

    expected = [
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "O", "X", "X"],
    ]

    test_board = [row[:] for row in board]
    Solution().solve(test_board)
    assert test_board == expected, f"expected {expected}, got {test_board}"

    my_test_board = [row[:] for row in board]
    MySolution().solve(my_test_board)
    assert my_test_board == expected, f"my solution failed: expected {expected}, got {my_test_board}"

    print("All Surrounded Regions tests passed.")
