from typing import List


class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []
        subset = []

        def dfs(i):
            # base case
            if i >= len(nums):
                result.append(subset.copy())
                return

            # decisions which include nums[i]
            subset.append(nums[i])
            dfs(i + 1)

            # decisions which don't include nums[i]
            subset.pop()
            dfs(i + 1)

        dfs(0)

        return result


solution = Solution()
nums = [1, 2, 3]
print(solution.subsets(nums))
