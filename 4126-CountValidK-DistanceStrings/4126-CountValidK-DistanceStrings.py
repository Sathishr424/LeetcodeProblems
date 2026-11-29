# Last updated: 11/29/2026, 10:40:51 AM
1class Solution:
2    def countValidStrings(self, n: int, k: int) -> int:
3        mod = 10**9 + 7
4        ans = 1
5        for i in range(k):
6            ans = ans * 26 % mod
7
8        for i in range(k, n):
9            ans = ans * 25 % mod
10
11        return ans