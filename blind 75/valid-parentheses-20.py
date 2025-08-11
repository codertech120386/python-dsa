class Solution:
    @staticmethod
    def valid_parentheses(s: str) -> bool:
        stack = []
        close_to_open_hash = {")": "(", "]": "[", "}": "{"}

        for char in s:
            if char in close_to_open_hash:
                if stack and stack[-1] == close_to_open_hash[char]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(char)

        return True if not stack else False


string = "(]"
print(Solution.valid_parentheses(string))
