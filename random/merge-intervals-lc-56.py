from typing import List


class Solution:
    @staticmethod
    def merge_intervals(intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        res = [intervals[0]]

        for start, end in intervals[1:]:
            last_end = res[-1][1]

            if start <= last_end:
                res[-1][1] = max(end, last_end)
            else:
                res.append([start, end])

        return res


# i = [[1, 3], [2, 6], [8, 10], [15, 18]]
# i = [[1, 4], [4, 5]]
# i = [[1, 4], [0, 4]]
# i = [[1, 4], [0, 1]]
i = [[1, 4], [0, 0]]
# i = [[2, 3], [4, 5], [6, 7], [8, 9], [1, 10]]
print(Solution.merge_intervals(i))
