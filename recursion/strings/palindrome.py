class Solution:
    def palindrome(self, s: str) -> str:
        def recursion(remaining_string):
            if len(remaining_string) == 0 or len(remaining_string) == 1:
                return True

            if remaining_string[0] == remaining_string[-1]:
                return recursion(remaining_string[1: len(remaining_string) - 1])
            else:
                return False

        return recursion(s)


solution = Solution()
string = "malayalam"
print(solution.palindrome(string))
