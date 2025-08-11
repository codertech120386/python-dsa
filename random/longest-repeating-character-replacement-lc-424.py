class Solution:
    @staticmethod
    def longest_repeating_character_replacement(s: str, k: int) -> int:
        chars_hash = {}
        max_length = 0
        left = 0

        for right in range(len(s)):
            chars_hash[s[right]] = 1 + chars_hash.get(s[right], 0)
            while (right - left + 1) - max(chars_hash.values()) > k:
                chars_hash[s[left]] -= 1
                left += 1
            max_length = max(max_length, right - left + 1)

        return max_length


# string, replacements = "ABAB", 2
# string, replacements = "AABABBBA", 1
string, replacements = "EQQEJDOBDPDPFPEIAQLQGDNIRDDGEHJIORMJPKGPLCPDFMIGHJNIIRSDSBRNJNROBALNSHCRFBASTLRMENCCIBJLGAITBFCSMPRO", 2
print(Solution.longest_repeating_character_replacement(string, replacements))
