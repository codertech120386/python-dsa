class Solution:
    @staticmethod
    def minimum_window_substring(s: str, t: str) -> str:
        target_dict, substring_dict = {}, {}
        substring, minimum_length = "", float("inf")
        for char in t:
            target_dict[char] = 1 + target_dict.get(char, 0)

        have, need = 0, len(target_dict.keys())
        left = 0
        for i, char in enumerate(s):
            if char in target_dict:
                substring_dict[char] = 1 + substring_dict.get(char, 0)
                if substring_dict[char] == target_dict[char]:
                    have += 1

                if have == need:
                    minimum_length, substring = Solution.get_substring(i, left, minimum_length, s, substring)

                    while have == need:
                        if s[left] in target_dict:
                            if substring_dict[s[left]] == target_dict[s[left]]:
                                have -= 1
                            substring_dict[s[left]] -= 1
                        minimum_length, substring = Solution.get_substring(i, left, minimum_length, s, substring)
                        left += 1

        return substring

    @staticmethod
    def get_substring(i, left, minimum_length, s, substring):
        if i - left + 1 < minimum_length:
            minimum_length = i - left + 1
            substring = s[left:i + 1]
        return minimum_length, substring


string, target = "acbbaca", "aba"
# string, target = "ADOBECODEBANC", "ABC"
print(Solution.minimum_window_substring(string, target))
