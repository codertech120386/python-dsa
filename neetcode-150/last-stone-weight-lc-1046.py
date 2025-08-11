import heapq
from typing import List


class Solution(object):
    @staticmethod
    def last_stone_weight(stones: List[int]) -> int:
        stones = [-stone for stone in stones]
        heapq.heapify(stones)

        while len(stones) > 1:
            heaviest = heapq.heappop(stones)
            heavier = heapq.heappop(stones)

            if heavier - heaviest:
                heapq.heappush(stones, heaviest - heavier)

        return abs(stones[0]) if len(stones) > 0 else 0


# s = [2, 7, 4, 1, 8, 1]
s = [1]
print(Solution.last_stone_weight(s))
