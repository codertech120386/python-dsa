from typing import List


class Solution:
    @staticmethod
    def insert_interval(
        intervals: List[List[int]], newInterval: List[int]
    ) -> List[List[int]]:
        result = []

        for i in range(len(intervals)):
            interval = intervals[i]
            if newInterval[1] < interval[0]:
                result.append(newInterval)
                return result + intervals[i:]
            elif newInterval[0] > interval[1]:
                result.append(interval)
            else:
                newInterval = [
                    min(newInterval[0], interval[0]),
                    max(newInterval[1], interval[1]),
                ]
        result.append(newInterval)

        return result


# ivals = [[1, 3], [6, 9]]
ivals = [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]]
new_ival = [4, 8]
print(Solution.insert_interval(ivals, new_ival))
