class Solution(object):
    @staticmethod
    def contains_duplicate(nums):
        nums_dict = {}

        for num in nums:
            if num in nums_dict:
                return True
            nums_dict[num] = 1

        return False


# numbers = [1, 2, 3, 1]
numbers = [1, 2, 3, 4]

print(Solution.contains_duplicate(numbers))
