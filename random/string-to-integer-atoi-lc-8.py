import re


class Solution(object):
    @staticmethod
    def convert_to_int32(val):
        if -(2**31) <= val < 2**31:
            return val
        return -(2**31) if val < 0 else 2**31

    @staticmethod
    def string_to_integer_atoi(s: str) -> int:
        result = ""
        regex_numbers = r"^[0-9]+$"

        for i, char in enumerate(s):
            if len(result) == 0:
                if char == " " or char == "+":
                    continue
                elif re.match(regex_numbers, char) or char == "." or char == "-":
                    result += char
                else:
                    break
            else:
                if re.match(regex_numbers, char) or char == ".":
                    result += char
                else:
                    break

        return Solution.convert_to_int32(int(result)) if len(result) > 0 else 0


# string = "42"
# string = " -042"
# string = "1337c0d3"
# string = "0-1"
# string = "words and 987"
string = "-91283472332"

print(Solution.string_to_integer_atoi(string))
