from typing import List


class Solution:
    def combination_sum(self, candidates: List[int], target: int) -> List[List[int]]:
        result = []

        def dfs(i, current, total):
            # base cases
            # 1. if we have the target
            if total == target:
                result.append(current.copy())
                return

            # 2. if i > candidates array length or total > target
            if i >= len(candidates) or total > target:
                return

            # branch 1 where we are adding the same element again
            current.append(candidates[i])
            dfs(i, current, total + candidates[i])

            # branch 2 where we are adding different element
            current.pop()
            dfs(i + 1, current, total)

        dfs(0, [], 0)
        return result


solution = Solution()
candidates = [2, 3, 6, 7]
target = 7
print(solution.combination_sum(candidates, target))
