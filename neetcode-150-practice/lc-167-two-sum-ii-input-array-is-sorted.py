from typing import List


class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left, right = 0, len(numbers) - 1

        while left < right:
            if numbers[left] + numbers[right] == target:
                return [left + 1, right + 1]
            elif numbers[left] + numbers[right] > target:
                right -= 1
            else:
                left += 1


solution = Solution()
# n = [2, 7, 11, 15]
# t = 9
# n = [2, 3, 4]
# t = 6
n = [-1, 0]
t = -1
print(solution.twoSum(n, t))
