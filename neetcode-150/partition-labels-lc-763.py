from typing import List


class Solution:
    @staticmethod
    def partition_labels(s: str) -> List[int]:
        results = []
        chars_end_dict = {}

        for i, char in enumerate(s):
            chars_end_dict[char] = i

        size, end, start = 1, 0, 0

        for char in s:
            size += 1
            end = max(end, chars_end_dict[char])

            if size > end:
                results.append(end - start + 1)
                start = 0

        return results


# t = "ababcbacadefegdehijhklij"
# t = "eccbbbbdec"
t = "e"
print(Solution.partition_labels(t))
