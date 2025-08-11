from typing import List


class Solution:
    def product_array_except_self(self, nums: List[int]) -> List[int]:
        results = [1] * len(nums)
        prefix_total = 1
        for i in range(len(nums)):
            results[i] = prefix_total
            prefix_total *= nums[i]

        postfix_total = 1
        for i in range(len(nums) - 1, -1, -1):
            results[i] *= postfix_total
            postfix_total *= nums[i]

        return results


n = [1, 2, 3, 4]
# n = [-1, 1, 0, -3, 3]
# n = [4, 3, 2, 1, 2]
solution = Solution()
print(solution.product_array_except_self(n))
