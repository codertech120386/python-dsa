from typing import List


class Solution:
    @staticmethod
    def pacific_atlantic_water_flow(heights: List[List[int]]) -> List[List[int]]:
        rows, cols = len(heights), len(heights[0])
        pac, atl = set(), set()

        def dfs(row, col, visit, prev_height):
            if (
                (row, col) in visit
                or row < 0
                or col < 0
                or row == rows
                or col == cols
                or heights[row][col] < prev_height
            ):
                return

            visit.add((row, col))

            dfs(row + 1, col, visit, heights[row][col])
            dfs(row - 1, col, visit, heights[row][col])
            dfs(row, col + 1, visit, heights[row][col])
            dfs(row, col - 1, visit, heights[row][col])

        for c in range(cols):
            dfs(0, c, pac, heights[0][c])
            dfs(rows - 1, c, atl, heights[rows - 1][c])

        for r in range(rows):
            dfs(r, 0, pac, heights[r][0])
            dfs(r, cols - 1, atl, heights[r][cols - 1])

        result = []

        for ROW in range(rows):
            for COL in range(cols):
                if (ROW, COL) in pac and (ROW, COL) in atl:
                    result.append([ROW, COL])

        return result


# n = [2, 3, 1, 1, 4]
h = [
    [1, 2, 2, 3, 5],
    [3, 2, 3, 4, 4],
    [2, 4, 5, 3, 1],
    [6, 7, 1, 4, 5],
    [5, 1, 1, 2, 4],
]
print(Solution.pacific_atlantic_water_flow(h))
