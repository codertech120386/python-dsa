from typing import List


class Solution:
    @staticmethod
    def rotting_oranges(grid: List[List[int]]) -> int:
        time = 0
        rows, cols = len(grid), len(grid[0])
        visited = set()

        def dfs(row, col):
            if (
                (row, col) in visited
                or row < 0
                or col < 0
                or row == rows
                or col == cols
                or grid[row][col] != 2
            ):
                return
            visited.add((row, col))

            if row + 1 < rows and grid[row + 1][col] == 1:
                grid[row + 1][col] = 2
                visited.add((row + 1, col))
            if row - 1 > -1 and grid[row - 1][col] == 1:
                grid[row - 1][col] = 2
                visited.add((row - 1, col))
            if col + 1 < cols and grid[row][col + 1] == 1:
                grid[row][col + 1] = 2
                visited.add((row, col + 1))
            if col - 1 > -1 and grid[row][col - 1] == 1:
                grid[row][col - 1] = 2
                visited.add((row, col - 1))

        while True:
            visited = set()
            time += 1
            grid_before = grid.copy()
            called = False
            for r in range(rows):
                for c in range(cols):
                    if (r, c) not in visited and grid[r][c] == 2:
                        called = True
                        dfs(r, c)
            if not called:
                return time

            different = False
            for r in range(rows):
                for c in range(cols):
                    if grid_before[r][c] != grid[r][c]:
                        different = True
                        break
            if not different:
                for r in range(rows):
                    for c in range(cols):
                        if grid[r][c] == 1:
                            return -1
                return time


h = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
print(Solution.rotting_oranges(h))
