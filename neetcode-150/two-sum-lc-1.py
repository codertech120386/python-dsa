class Solution(object):
    @staticmethod
    def two_sum(nums, target):
        nums_hash = {}
        for i, num in enumerate(nums):
            remainder = target - num
            if remainder in nums_hash:
                return [nums_hash[remainder], i]
            nums_hash[num] = i


# nums = [2, 7, 11, 15]
# target = 9
nums = [3, 2, 4]
target = 6

print(Solution.two_sum(nums, target))
