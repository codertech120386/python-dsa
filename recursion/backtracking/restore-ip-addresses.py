from collections import Counter
from typing import List


class Solution:
    def restore_ip_address(self, s: str) -> List[str]:
        char_set = set()

        def overlap(character_set, string):
            characters = Counter(character_set) + Counter(string)
            return max(characters.values()) > 1

        def backtrack(index: int):
            if index == len(arr):
                return len(char_set)

            result = 0

            if not overlap(char_set, arr[index]):
                for char in arr[index]:
                    char_set.add(char)

                result = backtrack(index + 1)

                for char in arr[index]:
                    char_set.remove(char)

            return max(result, backtrack(index + 1))

        return backtrack(0)


solution = Solution()
# arr = ["un", "iq", "ue"]
arr = ["cha", "r", "act", "ers"]
print(solution.restore_ip_address(arr))
