class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        memo = {'{': '}', '(': ')', '[': ']'}

        for char in s:
            if char in "{[(":
                stack.append(char)
            else:
                if not stack:
                    return False
                last = stack.pop()
                if memo[last] != char:
                    return False

        return len(stack) == 0