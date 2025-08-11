class Solution:
    @staticmethod
    def check_inclusion(s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False

        s1_list, temp_list = [0] * 26, [0] * 26
        for char in s1:
            char_place = ord(char) - ord("a")
            s1_list[char_place] = 1 + s1_list[char_place]

        # get the first fixed width window
        for i in range(len(s1)):
            char_place = ord(s2[i]) - ord("a")
            temp_list[char_place] = 1 + temp_list[char_place]

        if s1_list == temp_list:
            return True

        left, right = 0, len(s1)
        while right < len(s2):
            char_index_left = ord(s2[left]) - ord("a")
            temp_list[char_index_left] -= 1

            char_index_right = ord(s2[right]) - ord("a")
            temp_list[char_index_right] = 1 + temp_list[char_index_right]

            if s1_list == temp_list:
                return True
            left += 1
            right += 1
        return False


# string1, string2 = "ab", "eiodbaooo"
# string1, string2 = "ab", "eidboaooo"
# string1, string2 = "hello", "ooolleoooleh"
string1, string2 = "adc", "dcda"
print(Solution.check_inclusion(string1, string2))
