class Solution:
    @staticmethod
    def splitting_a_string_into_descending_consecutive_values(s: str) -> bool:
        def dfs(index, previous):
            if index == len(s):
                return True

            for j in range(index, len(s)):
                val = int(s[index:j + 1])
                if val + 1 == previous and dfs(j + 1, val):
                    return True
            return False

        for i in range(len(s) - 1):
            val = int(s[:i + 1])
            if dfs(i + 1, val):
                return True
        return False


string = "0090089"
print(Solution.splitting_a_string_into_descending_consecutive_values(string))
