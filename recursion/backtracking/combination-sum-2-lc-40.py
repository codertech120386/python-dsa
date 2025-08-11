from typing import List


class Solution:
    @staticmethod
    def combination_sum_two(candidates: List[int], target: int) -> List[List[int]]:
        result = []
        candidates.sort()

        def dfs(pos, current, t):
            # base condition
            if t == 0:
                result.append(current.copy())

            if t <= 0:
                return

            prev = -1
            for i in range(pos, len(candidates)):
                if candidates[i] == prev:
                    continue

                current.append(candidates[i])
                dfs(i + 1, current, t - candidates[i])

                current.pop()
                prev = candidates[i]

        dfs(0, [], target)
        return result


c = [10, 1, 2, 7, 6, 1, 5]
t = 8
print(Solution.combination_sum_two(c, t))
