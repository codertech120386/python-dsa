from typing import List


class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        result = []
        result_dict = {}
        for string in strs:
            sorted_string = "".join(sorted(string))
            if sorted_string in result_dict:
                result_dict[sorted_string].append(string)
            else:
                result_dict[sorted_string] = [string]

        for key, value in result_dict.items():
            result.append(value)
        return result


solution = Solution()
strings = ["eat", "tea", "tan", "ate", "nat", "bat"]
# strings = ["a"]
print(solution.groupAnagrams(strings))
