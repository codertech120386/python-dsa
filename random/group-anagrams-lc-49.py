from collections import defaultdict
from typing import List


class Solution:
    @staticmethod
    def group_anagrams(strs: List[str]) -> List[List[str]]:
        res = defaultdict(list)

        for str in strs:
            count = [0] * 26

            for char in str:
                count[ord(char) - ord("a")] += 1
            res[tuple(count)].append(str)

        return res.values()


s = ["eat", "tea", "tan", "ate", "nat", "bat"]
print(Solution.group_anagrams(s))
