class Solution:
    @staticmethod
    def minimum_window_substring(s: str, t: str) -> str:
        if len(s) < len(t):
            return ""
        len_result = len(s) + 1
        result = ""
        left = 0
        right = 0
        total_count_of_char_matches = 0
        char_hash = {char: 0 for char in t}
        target_hash = {}

        for char in t:
            target_hash[char] = 1 + target_hash.get(char, 0)

        while right < len(s) + 1:
            if right == len(s):
                while left < right:
                    if s[left] in char_hash:
                        char_hash[s[left]] -= 1
                        if char_hash[s[left]] < target_hash[s[left]]:
                            total_count_of_char_matches -= 1
                    else:
                        if total_count_of_char_matches == len(t):
                            if right - left - 1 < len_result:
                                len_result = right - left - 1
                                result = s[left + 1 : right]
                    left += 1

                return result
            current_char = s[right]
            if current_char in target_hash:
                if char_hash[current_char] < target_hash[current_char]:
                    char_hash[current_char] += 1
                    total_count_of_char_matches += 1
                else:
                    char_hash[current_char] += 1
                    while left < right:
                        if s[left] in char_hash:
                            char_hash[s[left]] -= 1
                            if char_hash[s[left]] < target_hash[s[left]]:
                                total_count_of_char_matches -= 1
                        else:
                            if total_count_of_char_matches == len(t):
                                if right - left + 1 < len_result:
                                    len_result = right - left + 1
                                    result = s[left : right + 1]
                        left += 1

                if total_count_of_char_matches == len(t):
                    if right - left + 1 < len_result:
                        len_result = right - left + 1
                        result = s[left : right + 1]
            right += 1

        return result


string = "ADOBECODEBANC"
target = "ABC"
# string = "A"
# target = "A"
# string = "A"
# target = "AA"
# string = "AB"
# target = "B"
print(Solution.minimum_window_substring(string, target))
