from typing import List


class Solution(object):
    @staticmethod
    def evaluate_reverse_polish_notation(tokens: List[str]) -> int:
        t_stack = []
        operators = ["+", "-", "*", "/"]

        for token in tokens:
            if token not in operators:
                t_stack.append(int(token))
            else:
                second = t_stack.pop()
                first = t_stack.pop()
                calculated_result = None
                if token == "+":
                    calculated_result = first + second
                elif token == "-":
                    calculated_result = first - second
                elif token == "*":
                    calculated_result = first * second
                elif token == "/":
                    calculated_result = int(first / second)

                t_stack.append(calculated_result)

        return t_stack[-1]


# t = ["2", "1", "+", "3", "*"]
# t = ["4", "13", "5", "/", "+"]
t = ["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]
print(Solution.evaluate_reverse_polish_notation(t))
