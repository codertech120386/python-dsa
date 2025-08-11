from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        results = []
        # sort the nums list
        nums.sort()
        # loop over the sorted list for the first number till numslen - 2 as we need 2 numbers after that also
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            # take left pointer and right pointer which start from i to nums_len - 1
            left, right = i + 1, len(nums) - 1
            # if the sum of all 3 greater than 0 then right -= 1 else left += 1
            while left < right:
                if (nums[i] + nums[left] + nums[right]) == 0:
                    results.append([nums[i], nums[left], nums[right]])
                    left += 1
                    while nums[left] == nums[left - 1] and left < right:
                        left += 1
                elif (nums[i] + nums[left] + nums[right]) > 0:
                    right -= 1
                else:
                    left += 1

        return results


# n = [-1, 0, 1, 2, -1, -4]
# n = [0, 1, 1]
n = [0, 0, 0, 0]
print(Solution().threeSum(n))
