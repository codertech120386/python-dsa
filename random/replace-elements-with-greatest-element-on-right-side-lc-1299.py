from typing import List


class Solution:
    @staticmethod
    def replace_elements_with_greatest_element_on_right_side(arr: List[int]) -> List[int]:
        right_max = -1

        for i in range(len(arr) - 1, -1, -1):
            new_max = max(right_max, arr[i])
            arr[i] = right_max
            right_max = new_max

        return arr


n = [17, 18, 5, 4, 6, 1]
print(Solution.replace_elements_with_greatest_element_on_right_side(n))
