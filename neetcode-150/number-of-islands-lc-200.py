import collections
from typing import List


class Solution:
    @staticmethod
    def number_of_islands(grid: List[List[str]]) -> int:
        if not grid:
            return 0
        rows, cols = len(grid), len(grid[0])
        visit = set()
        islands = 0

        def bfs(r, c):
            visit.add((r, c))
            q = collections.deque()
            q.append((r, c))

            while q:
                (r, c) = q.popleft()
                directions = [[1, 0], [-1, 0], [0, 1], [0, -1]]
                for dr, dc in directions:
                    row = r + dr
                    col = c + dc

                    if (
                        row in range(rows)
                        and col in range(cols)
                        and grid[row][col] == "1"
                        and (row, col) not in visit
                    ):
                        bfs(row, col)
                        visit.add((row, col))

        for row in range(rows):
            for col in range(cols):
                if (row, col) not in visit and grid[row][col] == "1":
                    bfs(row, col)
                    islands += 1
        return islands


n = [
    ["1", "1", "1", "1", "0"],
    ["1", "1", "0", "1", "0"],
    ["1", "1", "0", "0", "0"],
    ["0", "0", "0", "0", "0"],
]
# n = [
#     ["1", "1", "0", "0", "0"],
#     ["1", "1", "0", "0", "0"],
#     ["0", "0", "1", "0", "0"],
#     ["0", "0", "0", "1", "1"],
# ]
print(Solution.number_of_islands(n))
