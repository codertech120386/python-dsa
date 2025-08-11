class Solution:
    def split_string(self, s: str) -> bool:
        def dfs(index, previous):
            if index == len(s):
                return True
            for j in range(index, len(s)):
                val = int(s[index:j + 1])
                if val + 1 == previous and dfs(j + 1, val):
                    return True
            return False

        for i in range(len(s) - 1):
            first_value = int(s[:i + 1])

            if dfs(i + 1, first_value):
                return True


solution = Solution()
string = "050043"
print(solution.split_string(string))
