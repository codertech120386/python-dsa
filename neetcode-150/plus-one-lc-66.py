import math
from typing import List


class Solution:
    @staticmethod
    def plus_one(digits: List[int]) -> List[int]:
        result = []
        carry = 0
        for i in range(len(digits) - 1, -1, -1):
            if i == len(digits) - 1 or carry > 0:
                total = digits[i] + 1
                carry = math.floor(total / 10)
                result.append(total % 10)
            else:
                result.append(digits[i])

        if carry > 0:
            result.append(1)

        result.reverse()

        return result


# m = [1, 2, 3]
# m = [4, 3, 2, 1]
# m = [9]
m = [8, 9, 9, 9]
print(Solution.plus_one(m))
