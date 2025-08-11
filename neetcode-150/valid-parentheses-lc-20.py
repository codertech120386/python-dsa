class Solution(object):
    @staticmethod
    def valid_parentheses(s: str) -> bool:
        p_stack = [s[0]]

        for i in range(1, len(s)):
            if s[i] == "}":
                if len(p_stack) == 0 or p_stack[-1] != "{":
                    return False
                p_stack.pop()
            elif s[i] == ")":
                if len(p_stack) == 0 or p_stack[-1] != "(":
                    return False
                p_stack.pop()
            elif s[i] == "]":
                if len(p_stack) == 0 or p_stack[-1] != "[":
                    return False
                p_stack.pop()
            else:
                p_stack.append(s[i])

        return len(p_stack) == 0


# string = "()"
# string = "()[]{}"
# string = "(]"
string = "(){}}{"
print(Solution.valid_parentheses(string))
