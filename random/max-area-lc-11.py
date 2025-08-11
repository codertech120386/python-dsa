from typing import List


class Solution:
    @staticmethod
    def max_area(height: List[int]) -> int:
        maximum_area = 0
        left, right = 0, len(height) - 1

        while left < right:
            left_height = height[left]
            right_height = height[right]
            current_area = min(left_height, right_height) * (right - left)
            maximum_area = max(maximum_area, current_area)

            if left_height <= right_height:
                left += 1
            else:
                right -= 1

        return maximum_area


h = [2, 3, 4, 5, 18, 17, 6]
print(Solution.max_area(h))
