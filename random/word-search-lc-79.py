from typing import List


class Solution:
    @staticmethod
    def word_search(board: List[List[str]], word: str) -> bool:
        rows, cols = len(board), len(board[0])
        path = set()

        def dfs(row, col, index):
            if index == len(word):
                return True
            if row < 0 or col < 0 or \
                    row >= rows or col >= cols or \
                    board[row][col] != word[index] or (row, col) in path:
                return False

            path.add((row, col))
            result = dfs(row + 1, col, index + 1) or \
                     dfs(row, col + 1, index + 1) or dfs(row, col - 1, index + 1) or \
                     dfs(row - 1, col, index + 1)

            path.remove((row, col))
            return result

        for i in range(rows):
            for j in range(cols):
                if dfs(i, j, 0) is True:
                    return True
        return False


# b, w = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCCED"
# b, w = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "ABCB"
b, w = [["A", "B", "C", "E"], ["S", "F", "C", "S"], ["A", "D", "E", "E"]], "SEE"
print(Solution.word_search(b, w))
