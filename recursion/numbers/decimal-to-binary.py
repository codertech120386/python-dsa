class Solution:
    def decimal_to_binary(self, n: int) -> str:
        def recursion(number, result):
            if number == 0:
                return result

            result = str(number % 2) + result
            return recursion(number // 2, result)

        return recursion(n, "")


solution = Solution()
num = 233
print(solution.decimal_to_binary(num))
