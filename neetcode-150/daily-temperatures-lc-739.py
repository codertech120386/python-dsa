from typing import List


class Solution(object):
    @staticmethod
    def daily_temperatures(temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stack = []  # temp index pair

        for i, temp in enumerate(temperatures):
            while stack and temp > stack[-1][0]:
                stack_temp, stack_index = stack.pop()
                result[stack_index] = i - stack_index
            stack.append([temp, i])

        return result


temps = [73, 74, 75, 71, 69, 72, 76, 73]
# temps = [30, 40, 50, 60]
# temps = [30, 60, 90]
print(Solution.daily_temperatures(temps))
