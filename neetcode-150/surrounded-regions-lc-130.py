from typing import List


class Solution:
    @staticmethod
    def surrounded_regions(board: List[List[str]]) -> List[List[str]]:
        rows, cols = len(board), len(board[0])

        def dfs(row, col):
            if (
                row < 0
                or col < 0
                or row == rows
                or col == cols
                or board[row][col] != "O"
            ):
                return
            board[row][col] = "T"

            dfs(row + 1, col)
            dfs(row - 1, col)
            dfs(row, col + 1)
            dfs(row, col - 1)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O" and (r in [0, rows - 1] or c in [0, cols - 1]):
                    dfs(r, c)

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "O":
                    board[r][c] = "X"

        for r in range(rows):
            for c in range(cols):
                if board[r][c] == "T":
                    board[r][c] = "O"

        return board


# h = [
#     ["X", "X", "X", "X"],
#     ["X", "O", "O", "X"],
#     ["X", "X", "O", "X"],
#     ["X", "O", "X", "X"],
# ]

# h = [["X"]]
# h = [["O", "O", "O"], ["O", "O", "O"], ["O", "O", "O"]]
h = [
    ["X", "X", "X", "X"],
    ["X", "O", "O", "X"],
    ["X", "X", "O", "X"],
    ["X", "O", "X", "X"],
]
print(Solution.surrounded_regions(h))
