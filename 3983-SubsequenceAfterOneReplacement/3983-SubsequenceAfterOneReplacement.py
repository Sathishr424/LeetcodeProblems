# Last updated: 12/11/2026, 3:38:25 PM
1class Solution:
2    def canMakeSubsequence(self, s: str, t: str) -> bool:
3        n = len(s)
4        m = len(t)
5        if n > m: return False
6
7        prefix = [-1] * m
8        index = 0
9        for i in range(m):
10            if s[index] == t[i]:
11                prefix[i] = index
12                index += 1
13                if index == n: return True
14            else:
15                prefix[i] = index
16                
17        index = n-1
18        for i in range(m-1, -1, -1):
19            if prefix[i] == index: return True
20            if s[index] == t[i]:
21                index -= 1
22
23        return False