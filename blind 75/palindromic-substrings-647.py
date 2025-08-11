class Solution:
    @staticmethod
    def palindromic_substrings(s: str) -> int:
        result = 0

        for i in range(len(s)):
            # odd length palindromes
            result += Solution.check_palindrome(i, i, s)
            result += Solution.check_palindrome(i, i + 1, s)

        return result

    @staticmethod
    def check_palindrome(left, right, string):
        result = 0
        while left >= 0 and right < len(string) and string[left] == string[right]:
            result += 1
            left -= 1
            right += 1

        return result


st = "abc"
print(Solution.palindromic_substrings(st))
