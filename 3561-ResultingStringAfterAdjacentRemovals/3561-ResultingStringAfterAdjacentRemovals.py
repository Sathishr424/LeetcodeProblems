# Last updated: 12/5/2026, 2:40:41 PM
1class Solution:
2    def resultingString(self, s: str) -> str:
3        stack = []
4        for c in s:
5            a = ord(c) - ord('a')
6            if stack and ((a + 1) % 26 == stack[-1] or (stack[-1] + 1) % 26 == a):
7                stack.pop()
8            else:
9                stack.append(a)
10
11        return ''.join([chr(c + ord('a')) for c in stack])