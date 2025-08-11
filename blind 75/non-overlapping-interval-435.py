from typing import List


class Solution:
    @staticmethod
    def non_overlapping_interval(intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda i: i[0])

        result = 0
        prev_end = intervals[0][1]

        for start, end in intervals[1:]:
            if start >= prev_end:
                prev_end = end
            else:
                result += 1
                prev_end = min(end, prev_end)

        return result


ivals = [[1, 2], [2, 3], [3, 4], [1, 3]]
print(Solution.non_overlapping_interval(ivals))
