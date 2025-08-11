import collections
from typing import List


class Solution:
    @staticmethod
    def sliding_window_maximum(nums: List[int], k: int) -> List[int]:
        q = collections.deque()  # storing indices
        l, r = 0, 0
        result = []

        while r < len(nums):
            # pop smaller elements from the queue
            while q and nums[q[-1]] < nums[r]:
                q.pop()
            q.append(r)

            if l > q[0]:
                q.popleft()

            if (r + 1) >= k:
                result.append(nums[q[0]])
                l += 1

            r += 1
        return result


n = [1, 3, -1, -3, 5, 3, 6, 7]
window_length = 3

print(Solution.sliding_window_maximum(nums=n, k=window_length))
