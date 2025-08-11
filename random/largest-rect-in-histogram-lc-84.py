from typing import List


class Solution:
    @staticmethod
    def largest_rect_in_histogram(heights: List[int]) -> int:
        max_area = 0
        stack = []  # store (index, height)

        for i, height in enumerate(heights):
            start = i
            while stack and stack[-1][1] > height:
                index, h = stack.pop()
                max_area = max(max_area, h * (i - index))
                start = index
            stack.append((start, height))

        for i, h in stack:
            max_area = max(max_area, h * (len(heights) - i))
        return max_area


heights_list = [2, 1, 5, 6, 2, 3]
print(Solution.largest_rect_in_histogram(heights_list))
