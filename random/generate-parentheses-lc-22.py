from typing import List


class Solution:
    @staticmethod
    def generate_parentheses(n: int) -> List[str]:
        stack = []
        result = []

        def backtrack(open_count, close_count):
            if open_count == close_count == n:
                result.append("".join(stack))

            if open_count < n:
                stack.append("(")
                backtrack(open_count + 1, close_count)
                stack.pop()

            if close_count < open_count:
                stack.append(")")
                backtrack(open_count, close_count + 1)
                stack.pop()

        backtrack(0, 0)
        return result


num = 2
print(Solution.generate_parentheses(num))
