class Solution(object):
    @staticmethod
    def longest_substring_without_repeating_characters(s: str) -> int:
        if len(s) == 0:
            return 0

        char_hash = {s[0]: 1}
        longest = 1
        left, right = 0, 1

        while right < len(s):
            if s[right] in char_hash:
                longest = max(longest, right - left)
                while s[left] != s[right]:
                    del char_hash[s[left]]
                    left += 1
                left += 1
            else:
                char_hash[s[right]] = 1
            right += 1

        return max(longest, right - left)


string = "abcabcbb"
# string = "bbbbb"
# string = "pwwkew"

print(Solution.longest_substring_without_repeating_characters(string))
