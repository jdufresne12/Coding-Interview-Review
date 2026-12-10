class Solution:
    def isValid(self, s: str) -> bool:
        stack = list()

        for char in s:
            if char == "(" or char == "[" or char == "{":
                stack.append(char)
            else:
                if not stack: return False

                top = stack.pop()
                if char == ")" and top != "(": return False
                if char == "]" and top != "[": return False
                if char == "}" and top != "{": return False

        return not stack


if __name__ == "__main__":
    sol = Solution()

    print(sol.isValid("()"))        # true
    print(sol.isValid("()[]{}"))    # true
    print(sol.isValid("(]"))        # false
    print(sol.isValid("([])"))      # true
    print(sol.isValid("([)]"))      # false