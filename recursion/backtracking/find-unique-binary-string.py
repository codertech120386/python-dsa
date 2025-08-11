from typing import List


class Solution:
    def find_different_binary_string(self, nums: List[str]) -> str:
        str_set = {s for s in nums}

        def backtrack(i, current):
            if i == len(nums):
                result = "".join(current)
                return None if result in str_set else result

            result = backtrack(i + 1, current)
            if result:
                return result

            current[i] = "1"
            result = backtrack(i + 1, current)
            if result:
                return result

        return backtrack(0, ["0" for s in nums])


solution = Solution()
n = ["111", "011", "000"]
print(solution.find_different_binary_string(n))
