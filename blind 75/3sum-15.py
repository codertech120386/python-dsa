from typing import List


class Solution:
    def three_sum(self, nums: List[int]) -> List[List[int]]:
        sorted_nums = sorted(nums)
        result = []

        for i, num in enumerate(sorted_nums):
            num = sorted_nums[i]
            if i > 0 and num == sorted_nums[i - 1]:
                continue

            left, right = i + 1, len(sorted_nums) - 1

            while left < right:
                total = num + sorted_nums[left] + sorted_nums[right]
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    result.append([num, sorted_nums[left], sorted_nums[right]])
                    left += 1
                    while sorted_nums[left] == sorted_nums[left - 1] and left < right:
                        left += 1

        return result


solution = Solution()

nums = [-1, 0, 1, 2, -1, -4]
# nums = [0, 1, 1]
# nums = [0, 0, 0, 0]
print(solution.three_sum(nums))
