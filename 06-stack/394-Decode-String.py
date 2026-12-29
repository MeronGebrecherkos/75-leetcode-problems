class Solution:
    def decodeString(self, s: str) -> str:
        stack = []
        num = 0
        current = ""

        for char in s:
            if char.isdigit():
                num = num * 10 + int(char)

            elif char == '[':
                stack.append((current, num))
                current = ""
                num = 0

            elif char == ']':
                prev, count = stack.pop()
                current = prev + current * count

            else:
                current += char

        return current 
