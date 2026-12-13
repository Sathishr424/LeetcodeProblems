# Last updated: 12/13/2026, 10:18:58 AM
1class Solution:
2    def replaceDigits(self, s: str) -> str:
3        n = len(s)
4        ret = [s[i] for i in range(n)]
5        for i in range(1, n, 2):
6            ret[i] = chr(ord(s[i-1]) + int(s[i]))
7        return ''.join(ret)