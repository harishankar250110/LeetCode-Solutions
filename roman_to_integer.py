# Problem: 13. Roman to Integer
# Platform: LeetCode
# Language: Python

class Solution:
    def romanToInt(self, s: str) -> int:
        values = {
            "I": 1,
            "V": 5,
            "X": 10,
            "L": 50,
            "C": 100,
            "D": 500,
            "M": 1000,
        }

        total = 0
        prev_value = 0

        for ch in reversed(s):
            val = values[ch]
            if val < prev_value:
                total -= val
            else:
                total += val
            prev_value = val

        return total
