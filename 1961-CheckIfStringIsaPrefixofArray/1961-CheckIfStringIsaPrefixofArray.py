# Last updated: 12/19/2026, 11:37:32 AM
1class Solution:
2    def isPrefixString(self, s: str, words: list[str]) -> bool:
3        n = len(s)
4
5        index = 0
6        for word in words:
7            for c in word:
8                if index == n: return False
9                if c == s[index]:
10                    index += 1
11                else:
12                    return False
13            if index == n: return True
14
15        return False