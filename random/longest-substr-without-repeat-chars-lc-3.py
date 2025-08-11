class Solution:
    @staticmethod
    def longest_sub_str_without_repeat_chars(s: str) -> int:
        len_s = len(s)
        if len_s < 2:
            return len_s

        existing_charset = set()
        existing_charset.add(s[0])
        max_len = 0
        left, right = 0, 1

        while right < len_s:
            if s[right] in existing_charset:
                while s[left] != s[right]:
                    existing_charset.remove(s[left])
                    left += 1
                left += 1
            else:
                existing_charset.add(s[right])
            max_len = max(max_len, (right - left + 1))

            right += 1

        return max_len


string = "tmmzuxt"
print(Solution.longest_sub_str_without_repeat_chars(string))
