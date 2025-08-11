import collections
from typing import List


class Solution(object):
    @staticmethod
    def sliding_window_maximum(nums: List[int], k: int) -> List[int]:
        result = []
        q = collections.deque()
        left, right = 0, 0

        while right < len(nums):
            while q and nums[q[-1]] < nums[right]:
                q.pop()
            q.append(right)

            if left > q[0]:
                q.popleft()

            if (right + 1) >= k:
                result.append(nums[q[0]])
                left += 1
            right += 1

        return result


numbers = [1, 3, -1, -3, 5, 3, 6, 7]
window = 3
# numbers = [1]
# window = 1

print(Solution.sliding_window_maximum(numbers, window))
