'''
79. Word Search

Given an m x n board of characters and a word, return True if the word exists
in the grid. The word must be formed from sequentially adjacent cells
(up, down, left, right). A cell may not be used more than once in one path.

Example:
board = [
    ["A", "B", "C", "E"],
    ["S", "F", "C", "S"],
    ["A", "D", "E", "E"],
]
word = "ABCCED" -> True

Backtracking state:
- (row, col): current board cell
- index: character of word we need to match
- visited cells: cells already used in this path
'''

from typing import List


# 1. In-place DFS backtracking: Time O(rows * cols * 4^L) | Extra space O(L)
class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        word_length = len(word)
        directions = [(0, -1), (0, 1), (1, 0), (-1, 0)]

        def is_valid(row: int, col: int) -> bool:
            return 0 <= row < rows and 0 <= col < cols

        def dfs(row: int, col: int, index: int) -> bool:
            if index == word_length:
                return True

            if not is_valid(row, col) or board[row][col] != word[index]:
                return False

            # Mark this cell as used for the current path.
            original_char = board[row][col]
            board[row][col] = "#"

            found = False
            for row_change, col_change in directions:
                found = found or dfs(
                    row + row_change,
                    col + col_change,
                    index + 1,
                )

            # Undo: restore the board for another path.
            board[row][col] = original_char
            return found

        for row in range(rows):
            for col in range(cols):
                if board[row][col] == word[0] and dfs(row, col, 0):
                    return True

        return False


# 2. Visited-matrix backtracking: Time O(rows * cols * 4^L) | Extra space O(rows * cols)
class VisitedMatrixSolution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        row, col = len(board), len(board[0])
        visited = [[0] * col for _ in range(row)]
        directions = [(-1, 0), (1, 0), (0, 1), (0, -1)]

        def isExist(r: int, c: int, index: int) -> bool:
            # Every character has matched.
            if index >= len(word):
                return True

            # Explore the four adjacent cells for word[index].
            for dr, dc in directions:
                nr = r + dr
                nc = c + dc

                if (
                    0 <= nr < row
                    and 0 <= nc < col
                    and visited[nr][nc] == 0
                    and board[nr][nc] == word[index]
                ):
                    visited[nr][nc] = 1  # choose

                    if isExist(nr, nc, index + 1):
                        return True

                    visited[nr][nc] = 0  # undo

            return False

        # Try every cell that could be the first character of the word.
        for r in range(row):
            for c in range(col):
                if board[r][c] == word[0]:
                    visited[r][c] = 1

                    if isExist(r, c, 1):
                        return True

                    visited[r][c] = 0

        return False

'''
Interview memory hook:
    At each matching cell: mark -> try 4 directions -> unmark.

Important mistake to avoid:
    Never return from a successful recursive path before restoring the board.
    Store the result first, restore the cell, then return the result.
'''
