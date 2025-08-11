from typing import List


class Solution:
    def combination_sum_ii(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        result = []

        def backtrack(pos, current, target):
            if target == 0:
                result.append(current.copy())
            if target <= 0:
                return

            prev = -1
            for i in range(pos, len(candidates)):
                if candidates[i] == prev:
                    continue
                current.append(candidates[i])
                backtrack(i + 1, current, target - candidates[i])
                current.pop()
                prev = candidates[i]

        backtrack(0, [], target)
        return result


solution = Solution()
n = [10, 1, 2, 7, 6, 1, 5]
t = 8
print(solution.combination_sum_ii(n, t))
