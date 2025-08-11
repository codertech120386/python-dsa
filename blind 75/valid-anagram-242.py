class Solution:
    @staticmethod
    def valid_anagram(s: str, t: str) -> bool:
        return sorted(s) == sorted(t)


# ivals = [[1, 3], [6, 9]]
# string = "anagram"
# target = "nagaram"
string = "rat"
target = "car"
print(Solution.valid_anagram(string, target))
