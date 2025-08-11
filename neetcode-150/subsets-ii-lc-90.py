from typing import List


class Solution:
    @staticmethod
    def subsets_ii(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []

        def backtrack(i, subset):
            if i == len(nums):
                result.append(subset.copy())
                return

            subset.append(nums[i])
            backtrack(i + 1, subset)
            subset.pop()

            while i + 1 < len(nums) and nums[i + 1] == nums[i]:
                i += 1

            backtrack(i + 1, subset)

        backtrack(0, [])
        return result


n = [1, 2, 2]
print(Solution.subsets_ii(n))
