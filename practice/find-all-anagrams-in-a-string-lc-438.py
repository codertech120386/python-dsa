from typing import List


class Solution:
    @staticmethod
    def find_anagrams(s: str, p: str) -> List[int]:
        if len(s) < len(p):
            return []
        target_list = [0] * 26
        current_list = [0] * 26
        for char in p:
            target_list[ord("z") - ord(char)] += 1
        left = 0
        right = 0
        result = []

        while (right - left) < len(p):
            char = s[right]
            current_list[ord("z") - ord(char)] += 1
            if (right - left) < len(p):
                right += 1
        if target_list == current_list:
            result.append(left)

        while right < len(s):
            left_char = s[left]
            right_char = s[right]
            current_list[ord("z") - ord(left_char)] -= 1
            current_list[ord("z") - ord(right_char)] += 1

            if current_list == target_list:
                result.append(left + 1)

            left += 1
            right += 1

        return result


# string = "cbaebabacd"
# target = "abc"
string = "abab"
target = "ab"

print(Solution.find_anagrams(s=string, p=target))
