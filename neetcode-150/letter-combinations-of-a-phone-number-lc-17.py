from typing import List

digits_dict = {
    "2": "abc",
    "3": "def",
    "4": "ghi",
    "5": "jkl",
    "6": "mno",
    "7": "pqrs",
    "8": "tuv",
    "9": "wxyz",
}


class Solution:
    @staticmethod
    def letter_combinations_of_a_phone_number(digits: str) -> List[str]:
        result = []
        if digits == "":
            return result

        def backtrack(i, current):
            if i == len(digits):
                result.append("".join(current.copy()))
                return

            for digit_value in digits_dict[digits[i]]:
                current.append(digit_value)
                backtrack(i + 1, current)
                current.pop()

        backtrack(0, [])
        return result


solution = Solution()
n = "23"
print(solution.letter_combinations_of_a_phone_number(n))
