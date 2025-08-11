import heapq
from typing import List


class Solution(object):
    @staticmethod
    def kth_largest_element_in_an_array(nums: List[int], k: int) -> int:
        sign_changed_nums = [-num for num in nums]
        heapq.heapify(sign_changed_nums)
        for i in range(k):
            if i == k - 1:
                return -heapq.heappop(sign_changed_nums)
            heapq.heappop(sign_changed_nums)


# s = [3, 2, 3, 1, 2, 4, 5, 5, 6]
# quota = 4
# s = [3, 2, 1, 5, 6, 4]
s = [-1, -1]
quota = 2
print(Solution.kth_largest_element_in_an_array(s, quota))
