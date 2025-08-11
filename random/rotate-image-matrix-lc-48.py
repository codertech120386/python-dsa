from typing import List


class Solution:
    @staticmethod
    def rotate(matrix: List[List[int]]):
        left, right = 0, len(matrix) - 1

        while left < right:
            for i in range(right - left):
                top, bottom = left, right
                temp = matrix[top][left + i]

                # move bottom left to top left
                matrix[top][left + i] = matrix[bottom - i][left]

                # move bottom right to bottom left
                matrix[bottom - i][left] = matrix[bottom][right - i]

                # move top right to bottom right
                matrix[bottom][right - i] = matrix[top + i][right]

                # move top left to top right
                matrix[top + i][right] = temp

            right -= 1
            left += 1

        return matrix


m = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
print(Solution.rotate(m))
