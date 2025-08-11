class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        max_freq = 0
        left = 0
        chars_dict = {}
        result = 0

        for right, char in enumerate(s):
            chars_dict[char] = 1 + chars_dict.get(char, 0)
            max_freq = max(max_freq, chars_dict[char])

            while max_freq + k < right - left + 1:
                chars_dict[s[left]] -= 1
                left += 1

            result = max(result, right - left + 1)

        return result


# n = "ABAB"
# c = 2
n = "AABABBA"
c = 1
print(Solution().characterReplacement(n, c))
