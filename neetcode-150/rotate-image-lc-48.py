from typing import List


class Solution:
    @staticmethod
    def rotate_image(matrix: List[List[int]]) -> List[List[int]]:
        left, right = 0, len(matrix) - 1

        while left < right:
            for i in range(right - left):
                top, bottom = left, right
                top_left = matrix[top][left + i]
                matrix[top][left + i] = matrix[bottom - i][left]
                matrix[bottom - i][left] = matrix[bottom][right - i]
                matrix[bottom][right - i] = matrix[top + i][right]
                matrix[top + i][right] = top_left

            right -= 1
            left += 1

        return matrix


m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(Solution.rotate_image(m))
