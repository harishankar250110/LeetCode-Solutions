# Problem: 20. Valid Parentheses
# Platform: LeetCode
# Language: Python

class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {
            ")": "(",
            "}": "{",
            "]": "[",
        }
        openers = set(pairs.values())
        stack = []

        for ch in s:
            if ch in openers:
                stack.append(ch)
            else:
                if not stack or stack[-1] != pairs[ch]:
                    return False
                stack.pop()

        return len(stack) == 0
