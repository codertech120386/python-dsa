from typing import List


class Solution:
    @staticmethod
    def merge_interval(intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda i: i[0])
        output = [intervals[0]]

        for start, end in intervals[1:]:
            last_end = output[-1][1]

            if start <= last_end:
                output[-1][1] = max(last_end, end)
            else:
                output.append([start, end])

        return output


# ivals = [[1, 3], [6, 9]]
i_vals = [[1, 3], [2, 6], [8, 10], [15, 18]]
print(Solution.merge_interval(i_vals))
