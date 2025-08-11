class Solution(object):
    @staticmethod
    def product_of_array_except_self(nums):
        result = [1] * len(nums)
        prefix_total = 1
        for i in range(len(nums)):
            result[i] = prefix_total
            prefix_total *= nums[i]

        postfix_total = 1
        for i in range(len(nums) - 1, -1, -1):
            result[i] *= postfix_total
            postfix_total *= nums[i]

        return result


nums = [1, 2, 3, 4]

print(Solution.product_of_array_except_self(nums))
