from typing import List


class Solution:
    @staticmethod
    def top_k_elements(nums: List[int], k: int) -> List[int]:
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for num in nums:
            count[num] = 1 + count.get(num, 0)

        for num, count_of_num in count.items():
            freq[count_of_num].append(num)

        result = []

        for i in range(len(freq) - 1, -1, -1):
            if len(result) > k:
                break
            if freq[i]:
                result = result + freq[i]

        return result[:k]


# ivals = [[1, 3], [6, 9]]
nums_list = [1, 1, 1, 2, 2, 3]
target = 2
print(Solution.top_k_elements(nums_list, target))
