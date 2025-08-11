from typing import List


class Solution:
    @staticmethod
    def island_perimeter(grid: List[List[int]]) -> int:
        visited = set()

        def dfs(r, c):
            if r >= len(grid) or c >= len(grid[0]) or r < 0 or c < 0 or grid[r][c] == 0:
                return 1
            if (r, c) in visited:
                return 0

            visited.add((r, c))

            perimeter = dfs(r + 1, c)
            perimeter += dfs(r, c + 1)
            perimeter += dfs(r - 1, c)
            perimeter += dfs(r, c - 1)

            return perimeter

        for row in range(len(grid)):
            for col in range(len(grid[0])):
                if grid[row][col]:
                    return dfs(row, col)


g = [[0, 1, 0, 0], [1, 1, 1, 0], [0, 1, 0, 0], [1, 1, 0, 0]]
print(Solution.island_perimeter(g))
