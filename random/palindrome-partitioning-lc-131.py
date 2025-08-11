from typing import List


class Solution:
    @staticmethod
    def palindrome_partitioning(s: str) -> List[List[str]]:
        result = []
        partition = []
        len_s = len(s)

        def dfs(i):
            if i >= len_s:
                result.append(partition.copy())

            for j in range(i, len_s):
                if Solution.is_palindrome(s, i, j):
                    partition.append(s[i:j + 1])
                    dfs(j + 1)
                    partition.pop()

        dfs(0)
        return result

    @staticmethod
    def is_palindrome(string, left, right):
        while left < right:
            if string[left] != string[right]:
                return False

            left += 1
            right -= 1

        return True


given_string = "aab"
print(Solution.palindrome_partitioning(given_string))
