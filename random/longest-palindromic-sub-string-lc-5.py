class Solution:
    @staticmethod
    def longest_palindromic_sub_string(s: str) -> str:
        result = ""
        result_length = 0

        for i in range(len(s)):
            # odd length
            left, right = i, i
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left, result, result_length, right = Solution.update_results(left, result, result_length, right, s)

            # even length
            left, right = i, i + 1
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left, result, result_length, right = Solution.update_results(left, result, result_length, right, s)

        return result

    @staticmethod
    def update_results(left, result, result_length, right, s):
        if (right - left + 1) > result_length:
            result_length = right - left + 1
            result = s[left:right + 1]
        left -= 1
        right += 1
        return left, result, result_length, right


string = "babad"
print(Solution.longest_palindromic_sub_string(string))
