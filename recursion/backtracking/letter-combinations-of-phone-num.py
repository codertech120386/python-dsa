from typing import List


class Solution:
    def letter_combinations(self, digits: str) -> List[str]:
        result = []
        digits_to_char = {
            "2": "abc",
            "3": "def",
            "4": "ghi",
            "5": "jkl",
            "6": "mno",
            "7": "pqrs",
            "8": "tuv",
            "9": "wxyz"
        }

        def backtrack(i, current_string):
            if len(current_string) == len(digits):
                result.append(current_string)
                return
            for char in digits_to_char[digits[i]]:
                backtrack(i + 1, current_string + char)

        if digits:
            backtrack(0, "")

        return result


solution = Solution()
string = "23"
print(solution.letter_combinations(string))
