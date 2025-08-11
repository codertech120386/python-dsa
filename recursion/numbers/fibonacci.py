class Solution:
    def __init__(self):
        self.cached_fibs = {0: 1, 1: 1}

    def fibonacci(self, n: int) -> int:
        if n in self.cached_fibs:
            return self.cached_fibs[n]
        result = self.fibonacci(n - 1) + self.fibonacci(n - 2)
        self.cached_fibs[n] = result
        return result


solution = Solution()
num = 6
print(solution.fibonacci(num))
