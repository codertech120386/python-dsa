class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        s_len = len(s)
        if s_len == 0:
            return 0
        chars_dict = {s[0]: 1}
        max_length = 1
        left, right = 0, 1
        while right < s_len:
            if s[right] in chars_dict:
                while left < right:
                    if s[left] != s[right]:
                        del chars_dict[s[left]]
                        left += 1
                    else:
                        left += 1
                        break
            chars_dict[s[right]] = 1
            max_length = max(max_length, right - left + 1)
            right += 1

        return max_length


# string = "abcabcbb"
# string = "bbbb"
string = "dvdf"
print(Solution().lengthOfLongestSubstring(string))
