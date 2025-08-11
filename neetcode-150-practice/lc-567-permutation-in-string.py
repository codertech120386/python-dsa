class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_dict = {}
        for char in s1:
            s1_dict[char] = 1 + s1_dict.get(char, 0)
        s1_count = len(s1_dict.keys())
        s2_dict = {}
        matching_started = False
        s2_count = 0

        for char in s2:
            if char in s2_dict:
                if matching_started:
                    s2_dict[char] = 1 + s2_dict.get(char, 0)
                    if s2_dict[char] == s1_dict[char]:
                        s2_count += 1
                    elif s2_dict[char] > s1_dict[char]:
                        s2_dict[char] = 1
                    if s1_count == s2_count:
                        return True
                else:
                    s2_dict[char] = 1
                    matching_started = True
                    if s2_dict[char] == s1_dict[char]:
                        s2_count += 1
                    if s1_count == s2_count:
                        return True

        return False


string1 = "ab"
string2 = "eidbaooo"
print(Solution().checkInclusion(string1, string2))
