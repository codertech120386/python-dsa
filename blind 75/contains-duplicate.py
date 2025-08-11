from typing import List


class Solution:
    def contains_duplicate(self, nums: List[int]) -> bool:
        nums_set = set()
        for num in nums:
            if num in nums_set:
                return True
            else:
                nums_set.add(num)
        return False


# n = [1, 2, 3, 1]
n = [1, 2, 3, 4]
solution = Solution()
print(solution.contains_duplicate(n))
