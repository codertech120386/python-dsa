from typing import List


class Solution:
    @staticmethod
    def insert_interval(
        intervals: List[List[int]], newInterval: List[int]
    ) -> List[List[int]]:
        result = []

        if len(intervals) == 0:
            return [newInterval]

        for i, interval in enumerate(intervals):
            if newInterval[1] < interval[0]:
                result.append(newInterval)
                return result + intervals[i:]
            elif newInterval[0] > interval[1]:
                result.append(interval)
            else:
                newInterval[0] = min(newInterval[0], interval[0])
                newInterval[1] = max(newInterval[1], interval[1])

        result.append(newInterval)

        return result


# i = [[1, 3], [6, 9]]
# n = [2, 5]
i = [[1, 5]]
n = [2, 3]
print(Solution.insert_interval(i, n))
