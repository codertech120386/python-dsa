from typing import List


class Solution:
    def max_prod_sub_array(self, nums: List[int]) -> int:
        res = max(nums)
        current_max, current_min = 1, 1

        for num in nums:
            if num == 0:
                current_max, current_min = 1, 1
                continue

            temp = num * current_max
            current_max = max(num, num * current_max, num * current_min)
            current_min = min(num, temp, num * current_min)
            res = max(res, current_max)

        return res


n = [2, 3, -2, 4]
solution = Solution()
print(solution.max_prod_sub_array(n))
