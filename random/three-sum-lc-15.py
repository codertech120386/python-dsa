from typing import List


class Solution:
    @staticmethod
    def three_sum(nums: List[int]) -> List[List[int]]:
        result = []

        nums.sort()

        for i, num in enumerate(nums):
            if i > 0 and num == nums[i - 1]:
                continue
            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[left] + nums[right] + num
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    result.append([num, nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
                        continue

        return result


n = [-1, 0, 1, 2, -1, -4, -2, -3, 3, 0, 4]
print(Solution.three_sum(n))
