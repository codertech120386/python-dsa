class Solution(object):
    @staticmethod
    def minimum_window_substring(s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        min_length, min_length_substring = len(s) + 1, ""
        t_hash, s_hash = {}, {}
        left, right = 0, 0

        for char in t:
            t_hash[char] = 1 + t_hash.get(char, 0)

        achieved, target = 0, len(t_hash.keys())

        while right < len(s):
            if s[right] in t_hash:
                s_hash[s[right]] = 1 + s_hash.get(s[right], 0)
                if s_hash[s[right]] == t_hash[s[right]]:
                    achieved += 1

                if achieved == target:
                    if right - left + 1 < min_length:
                        min_length = right - left + 1
                        min_length_substring = s[left : right + 1]

                    while achieved == target:
                        if s[left] in s_hash:
                            s_hash[s[left]] -= 1
                            if s_hash[s[left]] < t_hash[s[left]]:
                                achieved -= 1
                            if right - left + 1 < min_length:
                                min_length = right - left + 1
                                min_length_substring = s[left : right + 1]
                        left += 1
            right += 1

        if achieved == target:
            while achieved == target:
                if s[left] in s_hash:
                    s_hash[s[left]] -= 1
                    if s_hash[s[left]] < t_hash[s[left]]:
                        achieved -= 1
                    else:
                        if right - left + 1 < min_length:
                            min_length = right - left + 1
                            min_length_substring = s[left : right + 1]
                left += 1

        return min_length_substring


# string1 = "ADOBECODEBANC"
# string2 = "ABC"
string1 = "a"
string2 = "a"

print(Solution.minimum_window_substring(string1, string2))
