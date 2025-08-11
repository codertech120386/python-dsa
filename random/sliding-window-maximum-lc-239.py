from collections import deque
from typing import List


class Solution:
    @staticmethod
    def sliding_window_maximum(nums: List[int], k: int) -> List[int]:
        output = []
        q = deque()
        left = right = 0

        while right < len(nums):
            # pop smaller values than q
            while q and nums[q[-1]] < nums[right]:
                q.pop()
            q.append(right)

            # remove left val from window
            if left > q[0]:
                q.popleft()

            if (right + 1) >= k:
                output.append(nums[q[0]])
                left += 1
            right += 1

        return output


n, window = [1, 3, -1, -3, 5, 3, 6, 7], 3
print(Solution.sliding_window_maximum(n, window))
