class Solution(object):
    @staticmethod
    def permutation_in_string(s1: str, s2: str) -> bool:
        if len(s2) < len(s1):
            return False

        s1_list, temp_list = [0] * 26, [0] * 26
        left, right = 0, len(s1)

        for char in s1:
            s1_list[ord(char) - ord("a")] += 1

        for i in range(len(s1)):
            temp_list[ord(s2[i]) - ord("a")] += 1

        if s1_list == temp_list:
            return True

        while right < len(s2):
            temp_list[ord(s2[left]) - ord("a")] -= 1
            temp_list[ord(s2[right]) - ord("a")] += 1

            if s1_list == temp_list:
                return True

            left += 1
            right += 1

        return False


# string1 = "ab"
# string2 = "eidbaooo"
# string2 = "eidboaoo"
# string1 = "hello"
# string2 = "ooolleoooleh"
string1 = "adc"
string2 = "dcda"

print(Solution.permutation_in_string(string1, string2))
