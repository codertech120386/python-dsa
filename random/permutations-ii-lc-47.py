from typing import List


class Solution:
    @staticmethod
    def permute_unique(nums: List[int]) -> List[List[int]]:
        result = []
        permutation = []
        nums_hash = {}

        for num in nums:
            nums_hash[num] = 1 + nums_hash.get(num, 0)

        def dfs():
            if len(permutation) == len(nums):
                result.append(permutation.copy())
                return

            for number in nums_hash:
                if nums_hash[number] > 0:
                    permutation.append(number)
                    nums_hash[number] -= 1
                    dfs()
                    permutation.pop()
                    nums_hash[number] += 1

        dfs()
        return result


n = [1, 1, 2]
print(Solution.permute_unique(n))
