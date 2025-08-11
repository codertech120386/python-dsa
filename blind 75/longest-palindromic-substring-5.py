class Solution:
    @staticmethod
    def longest_palindromic_substring(s: str) -> str:
        result = ""
        len_of_result = 0

        for i in range(len(s)):
            # odd length palindromes
            l, r = i, i
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > len_of_result:
                    result = s[l : r + 1]
                    len_of_result = r - l + 1
                l -= 1
                r += 1

            # even length palindromes
            l, r = i, i + 1
            while l >= 0 and r < len(s) and s[l] == s[r]:
                if (r - l + 1) > len_of_result:
                    result = s[l : r + 1]
                    len_of_result = r - l + 1
                l -= 1
                r += 1

        return result


string = "cbbd"
print(Solution.longest_palindromic_substring(string))
