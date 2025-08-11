class Solution(object):
    @staticmethod
    def three_sum(nums):
        result = []

        nums.sort()

        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            left, right = i + 1, len(nums) - 1
            while left < right:
                total = nums[i] + nums[left] + nums[right]
                if total > 0:
                    right -= 1
                elif total < 0:
                    left += 1
                else:
                    result.append([nums[i], nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
        return result


# numbers = [-1, 0, 1, 2, -1, -4]
# numbers = [0, 1, 1]
# numbers = [0, 0, 0]
numbers = [0, 0, 0, 0]

print(Solution.three_sum(numbers))
