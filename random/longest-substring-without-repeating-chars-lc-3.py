class Solution:
    @staticmethod
    def length_of_longest_substring(s: str) -> int:
        len_s = len(s)
        if len_s < 2:
            return len_s

        visited = set(s[0])
        left, right = 0, 1
        max_length = 1

        while left <= right < len_s:
            char = s[right]
            if char in visited:
                while s[left] != char:
                    visited.remove(s[left])
                    left += 1
                left += 1
            else:
                visited.add(char)
                max_length = max(max_length, len(visited))
            right += 1

        return max_length


string = "abcabcbb"
# string = "pwwkew"
print(Solution.length_of_longest_substring(string))
