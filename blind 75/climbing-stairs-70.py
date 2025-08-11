class Solution:
    @staticmethod
    def climbing_stairs(n: int) -> int:
        one, two = 1, 1

        for i in range(n - 1):
            temp = one
            one = one + two
            two = temp

        return one


solution = Solution()
# nums = 2
nums = 3
# nums = 5
print(solution.climbing_stairs(nums))
