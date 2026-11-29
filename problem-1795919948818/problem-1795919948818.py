# Last updated: 11/29/2026, 8:09:08 AM
1class Solution:
2    def countValidStrings(self, n: int, k: int) -> int:
3        mod = 10**9 + 7
4        cnts = [26] * n
5        for i in range(n-k):
6            cnts[i] = min(26, cnts[i])
7            cnts[i + k] = 25
8
9        ans = 1
10        for i in range(n):
11            ans = ans * cnts[i] % mod
12
13        return ans