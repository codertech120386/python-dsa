class Solution:
    def reverse(self, s: str) -> str:
        def recursion(i, remaining_string):
            if remaining_string == "":
                return ""

            return recursion(i + 1, s[i: len(s)]) + remaining_string[0]

        return recursion(1, s)


solution = Solution()
string = "hello"
print(solution.reverse(string))
