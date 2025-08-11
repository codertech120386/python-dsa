from typing import List


class Solution:
    def solve_n_queens(self, n: int) -> List[List[str]]:
        cols = set()
        positiveDiagonal = set()
        negativeDiagonal = set()
        result = []

        board = [["."] * n for i in range(n)]

        def backtrack(row):
            if row == n:
                copy = ["".join(r) for r in board]
                result.append(copy)
                return

            for col in range(n):
                if col in cols or (row + col) in positiveDiagonal or (row - col) in negativeDiagonal:
                    continue

                cols.add(col)
                positiveDiagonal.add(row + col)
                negativeDiagonal.add(row - col)
                board[row][col] = "Q"

                backtrack(row + 1)

                cols.remove(col)
                positiveDiagonal.remove(row + col)
                negativeDiagonal.remove(row - col)
                board[row][col] = "."

        backtrack(0)
        return result


solution = Solution()
n = 4
print(solution.solve_n_queens(n))
