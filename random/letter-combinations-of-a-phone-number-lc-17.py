from typing import List


class Solution:
    @staticmethod
    def letter_combinations_of_a_phone_number(digits: str) -> List[str]:
        result = []
        digits_hash = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"]
        }

        def backtrack(i, current_string):
            if len(current_string) == len(digits):
                result.append(current_string)
                return
            for c in digits_hash[digits[i]]:
                backtrack(i + 1, current_string + c)

        if len(digits):
            backtrack(0, "")

        return result


d = "23"
print(Solution.letter_combinations_of_a_phone_number(d))
