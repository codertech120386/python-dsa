from typing import List


class Solution:
    def partition(self, s: str) -> List[List[str]]:
        result = []
        partitions = []

        def dfs(i):
            if i >= len(s):
                result.append(partitions.copy())
                return

            for j in range(i, len(s)):
                if self.is_palindrome(s, i, j):
                    partitions.append(s[i:j + 1])
                    dfs(j + 1)
                    partitions.pop()

        dfs(0)
        return result

    @staticmethod
    def is_palindrome(s, start, end) -> bool:
        while start < end:
            if s[start] != s[end]:
                return False
            start += 1
            end -= 1

        return True


solution = Solution()
string = "aab"
print(solution.partition(string))
