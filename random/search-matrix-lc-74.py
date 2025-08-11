from typing import List


class Solution:
    @staticmethod
    def search_matrix(matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])

        top, bottom, mid = 0, rows - 1, None

        while top <= bottom:
            mid = (top + bottom) // 2
            if target > matrix[mid][-1]:
                top = mid + 1
            elif target < matrix[mid][0]:
                bottom = mid - 1
            else:
                break

        if not top <= bottom:
            return False

        row = matrix[mid]
        left, right = 0, cols - 1

        while left <= right:
            middle = (left + right) // 2

            if target > row[middle]:
                left = middle + 1
            elif target < row[middle]:
                right = middle - 1
            else:
                return True

        return False


m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
t = 3
print(Solution.search_matrix(m, t))
