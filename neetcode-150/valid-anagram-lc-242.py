class Solution(object):
    @staticmethod
    def is_anagram(s, t):
        s_list, t_list = [0] * 26, [0] * 26
        s_list_string, t_list_string = "", ""
        for char in s:
            s_list[ord(char) - ord("a")] += 1

        for i in range(len(s_list)):
            s_list_string += str(s_list[i])

        for char in t:
            t_list[ord(char) - ord("a")] += 1

        for i in range(len(t_list)):
            t_list_string += str(t_list[i])

        return s_list_string == t_list_string


# numbers = [1, 2, 3, 1]
# s = "anagram"
# t = "nagaram"
s = "rat"
t = "car"

print(Solution.is_anagram(s, t))
