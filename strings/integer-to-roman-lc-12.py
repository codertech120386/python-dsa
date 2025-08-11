class Solution:
    @staticmethod
    def integer_to_roman(num: int) -> str:
        result = ""
        roman_numerals = {
            "M": 1000,
            "D": 500,
            "C": 100,
            "L": 50,
            "X": 10,
            "V": 5,
            "I": 1,
        }
        roman_numerals_list = ["M", "D", "C", "L", "X", "V", "I"]

        for roman_numeral in roman_numerals_list:
            while num >= roman_numerals[roman_numeral]:
                result += roman_numeral
                num -= roman_numerals[roman_numeral]

        return result


n = 3
# n = 58
print(Solution.integer_to_roman(n))
