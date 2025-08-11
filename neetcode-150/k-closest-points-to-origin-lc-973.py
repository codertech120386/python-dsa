import heapq
from typing import List


class Solution(object):
    @staticmethod
    def k_closest_points_to_origin(points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []
        result = []
        for x, y in points:
            distance = (x**2) + (y**2)
            min_heap.append([distance, x, y])

        heapq.heapify(min_heap)

        for i in range(k):
            dist, x, y = heapq.heappop(min_heap)
            result.append([x, y])

        return result


# s = [[1, 3], [-2, 2]]
# quota = 1
s = [[3, 3], [5, -1], [-2, 4]]
quota = 2
print(Solution.k_closest_points_to_origin(s, quota))
