from typing import List


class Solution:
    @staticmethod
    def set_matrix_zeroes(matrix: List[List[int]]) -> List[List[int]]:
        rows, cols = len(matrix), len(matrix[0])
        rows_list, cols_list = [1] * rows, [1] * cols
        for i in range(rows):
            for j in range(cols):
                if matrix[i][j] == 0:
                    rows_list[i] = 0
                    cols_list[j] = 0

        for i in range(len(rows_list)):
            if rows_list[i] == 0:
                for col in range(cols):
                    matrix[i][col] = 0

        for i in range(len(cols_list)):
            if cols_list[i] == 0:
                for row in range(rows):
                    matrix[row][i] = 0

        return matrix


# m = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
m = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
print(Solution.set_matrix_zeroes(m))
