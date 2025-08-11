from typing import List


class Solution:
    def backtrack_permutations(self, nums: List[int]) -> List[List[int]]:
        result = []
        if len(nums) == 1:
            return [nums.copy()]

        for i in range(len(nums)):
            n = nums.pop(0)
            perms = self.backtrack_permutations(nums)

            for perm in perms:
                perm.append(n)
            result.extend(perms)
            nums.append(n)

        return result


solution = Solution()
n = [1, 2, 3]
print(solution.backtrack_permutations(n))
