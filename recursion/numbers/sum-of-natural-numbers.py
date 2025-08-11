class Solution:
    def sum_of_natural_numbers(self, n: int) -> str:
        def recursion(i):
            if i <= 1:
                return i

            return i + recursion(i - 1)

        return recursion(n)


solution = Solution()
num = 10
print(solution.sum_of_natural_numbers(num))
