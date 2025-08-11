from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        max_water = 0
        left, right = 0, len(height) - 1

        while left < right:
            current_water = min(height[left], height[right]) * (right - left)
            max_water = max(max_water, current_water)

            if height[left] < height[right]:
                left += 1
            else:
                right -= 1

        return max_water


# n = [1, 8, 6, 2, 5, 4, 8, 3, 7]
# n = [1, 1]
n = [8, 7, 2, 1]
print(Solution().maxArea(n))
