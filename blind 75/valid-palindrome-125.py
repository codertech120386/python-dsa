class Solution:
    @staticmethod
    def valid_palindrome(s: str) -> bool:
        # solution 1
        # new_str = ""
        #
        # for char in s:
        #     if char.isalnum():
        #         new_str += char.lower()
        #
        # return new_str == new_str[::-1]

        # solution 2 :- 2 pointers
        left, right = 0, len(s) - 1

        while left < right:
            while left < len(s) and not s[left].isalnum():
                if left == (len(s) - 1):
                    s += "a"
                left += 1
            while right >= 0 and not s[right].isalnum():
                if right == 0:
                    s = "a" + s[:]
                    left += 1
                right -= 1

            if s[left].lower() != s[right].lower():
                return False

            left += 1
            right -= 1

        return True


string = ".,"
print(Solution.valid_palindrome(string))
