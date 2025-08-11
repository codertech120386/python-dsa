from typing import List


class Solution:
    @staticmethod
    def group_anagrams(strs: List[str]) -> List[List[str]]:
        result = {}

        for s in strs:
            count = [0] * 26

            for char in s:
                count[ord(char) - ord("a")] += 1

            key = tuple(count)
            if key in result:
                result[key].append(s)
            else:
                result[key] = [s]

        return list(result.values())


string = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(Solution.group_anagrams(string))
