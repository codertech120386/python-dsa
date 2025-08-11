from typing import List


class Solution:
    @staticmethod
    def combination_sum(candidates: List[int], target: int) -> List[List[int]]:
        result = []

        def dfs(i, current, total):
            if total == target:
                result.append(current.copy())
                return
            elif i >= len(candidates) or total > target:
                return

            current.append(candidates[i])
            dfs(i, current, total + candidates[i])

            current.pop()
            dfs(i + 1, current, total)

        dfs(0, [], 0)

        return result


c = [2, 3, 6, 7]
t = 7
print(Solution.combination_sum(c, t))
