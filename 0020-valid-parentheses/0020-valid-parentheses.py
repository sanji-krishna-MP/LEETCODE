class Solution(object):
    def isValid(self, s):
        if len(s) % 2 != 0:
            return False

        stack = []
        pairs = {')': '(', ']': '[', '}': '{'}

        for ch in s:
            if ch in '([{':
                stack.append(ch)
            else:
                if not stack or stack[-1] != pairs.get(ch):
                    return False
                stack.pop()

        return len(stack) == 0
