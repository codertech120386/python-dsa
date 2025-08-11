import math
from typing import List


class Solution(object):
    @staticmethod
    def koko_eating_bananas(piles: List[int], h: int) -> int:
        left, right = 1, max(piles)
        min_time = right

        while left <= right:
            mid = (left + right) // 2
            hours = 0
            for pile in piles:
                hours += math.ceil(pile / mid)
            if hours > h:
                left = mid + 1
            else:
                min_time = min(min_time, mid)
                right = mid - 1
        return min_time


# p = [3, 6, 7, 11]
# hours = 8
p = [30, 11, 23, 4, 20]
hours = 6
print(Solution.koko_eating_bananas(p, hours))
