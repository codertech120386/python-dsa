class Solution(object):
    @staticmethod
    def longest_repeating_character_replacement(s: str, k: int) -> int:
        max_freq = 0
        left = 0
        char_hash = {}
        result = 0

        for right in range(len(s)):
            char_hash[s[right]] = 1 + char_hash.get(s[right], 0)
            max_freq = max(max_freq, char_hash[s[right]])

            while max_freq + k < right - left + 1:
                char_hash[s[left]] -= 1
                left += 1

            result = max(result, right - left + 1)

        return result


string = "ABAB"
quota = 2
# string = "AABABBA"
# quota = 1

print(Solution.longest_repeating_character_replacement(string, quota))
