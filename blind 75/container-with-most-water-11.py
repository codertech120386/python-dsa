from typing import List


class Solution:
    def container_with_most_water(self, height: List[int]) -> int:
        result = 0
        left, right = 0, len(height) - 1

        while left < right:
            left_bar = height[left]
            right_bar = height[right]

            if left_bar < right_bar:
                total_water_capacity = (right - left) * left_bar
                left += 1
            else:
                total_water_capacity = (right - left) * right_bar
                right -= 1

            result = max(result, total_water_capacity)

        return result


solution = Solution()
h = [1, 8, 6, 2, 5, 4, 8, 3, 7]
# h = [1, 1]
print(solution.container_with_most_water(h))
