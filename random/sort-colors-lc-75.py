from typing import List


class Solution:
    @staticmethod
    def sort_colors(nums: List[int]) -> None:
        # buckets_dict = {0: 0, 1: 0, 2: 0}
        #
        # for num in nums:
        #     buckets_dict[num] += 1
        #
        # current_index = 0
        # for i in range(3):
        #     for j in range(buckets_dict[i]):
        #         nums[current_index] = i
        #         current_index += 1

        left, right = 0, len(nums) - 1
        i = 0

        def swap(i, j):
            tmp = nums[i]
            nums[i] = nums[j]
            nums[j] = tmp

        while i <= right:
            if nums[i] == 0:
                swap(left, i)
                left += 1
            elif nums[i] == 2:
                swap(i, right)
                right -= 1
                i -= 1
            i += 1

        print(f"nums: {nums}")


n = [2, 0, 2, 1, 1, 0]
print(Solution.sort_colors(n))
