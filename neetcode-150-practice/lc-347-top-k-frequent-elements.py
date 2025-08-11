import heapq
import heapq as hq
from typing import List


class Solution:
    # def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    #     nums_len = len(nums)
    #     bucket = [[] for i in range(nums_len)]
    #     bucket_dict = {}
    #
    #     for num in nums:
    #         bucket_dict[num] = 1 + bucket_dict.get(num, 0)
    #
    #     print(bucket_dict)
    #     for key, value in bucket_dict.items():
    #         bucket[value - 1].append(key)
    #
    #     print(bucket)
    #     result = []
    #     for i in range(nums_len - 1, -1, -1):
    #         if len(bucket[i]) > 0:
    #             for num in bucket[i]:
    #                 k -= 1
    #                 result.append(num)
    #
    #         if k == 0:
    #             break
    #     return result

    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        result = []
        bucket_dict = {}
        bucket_dict_count = {}
        target = k

        for num in nums:
            bucket_dict[num] = 1 + bucket_dict.get(num, 0)

        for num, count in bucket_dict.items():
            neg_count = -abs(count)
            if neg_count in bucket_dict_count:
                bucket_dict_count[neg_count].append(num)
            else:
                bucket_dict_count[neg_count] = [num]

        bucket_list = list(bucket_dict_count.items())

        hq.heapify(bucket_list)

        while target > 0:
            nums_list = heapq.heappop(bucket_list)
            for num in nums_list[1]:
                if target > 0:
                    target -= 1
                    result.append(num)
        return result


solution = Solution()
n = [1, 1, 1, 2, 2, 3]
k = 1
print(solution.topKFrequent(n, k))
