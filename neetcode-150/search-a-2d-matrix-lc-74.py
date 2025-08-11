from typing import List


class Solution(object):
    @staticmethod
    def search_a_2d_matrix(matrix: List[List[int]], target: int) -> bool:
        rows, cols = len(matrix), len(matrix[0])
        left, right = 0, rows - 1
        search_row = matrix[0] if rows == 1 else None

        if not search_row:
            while left <= right:
                mid = left + ((right - left) // 2)
                mid_start, mid_end = matrix[mid][0], matrix[mid][cols - 1]
                if mid_start <= target <= mid_end:
                    search_row = matrix[mid]
                    break
                elif mid_start > target:
                    right = mid - 1
                else:
                    left = mid + 1

        if not search_row:
            return False

        left, right = 0, cols - 1
        while left <= right:
            mid = left + ((right - left) // 2)
            if search_row[mid] == target:
                return True
            elif search_row[mid] < target:
                left = mid + 1
            else:
                right = mid - 1

        return False


# m = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
m = [[1], [3]]
tgt =
# tgt = 13
print(Solution.search_a_2d_matrix(m, tgt))
