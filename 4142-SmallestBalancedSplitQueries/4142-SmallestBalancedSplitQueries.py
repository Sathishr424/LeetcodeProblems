# Last updated: 12/13/2026, 10:02:27 AM
1class Solution:
2    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
3        n = len(s)
4        alp_s = [ord(c) - ord('a') for c in s]
5        balanced = [[-1] * 26 for _ in range(26)]
6
7        prefix = [[0] * 26 for _ in range(n)]
8        suffix = [[0] * 26 for _ in range(n + 1)]
9        for i in range(n):
10            for a in range(26):
11                prefix[i][a] = prefix[i-1][a]
12            prefix[i][alp_s[i]] = 1
13
14        for i in range(n-1, -1, -1):
15            for a in range(26):
16                suffix[i][a] = suffix[i+1][a]
17            suffix[i][alp_s[i]] = 1
18
19        for a in range(26):
20            for b in range(a, 26):
21                l = 0
22                r = n-2
23
24                while l < r:
25                    mid = (l + r) // 2
26
27                    left = 0
28                    right = 0
29                    for c in range(a, b + 1):
30                        left += prefix[mid][c]
31                        right += suffix[mid + 1][c]
32
33                    if left >= right:
34                        r = mid
35                    else:
36                        l = mid + 1
37
38                left = 0
39                right = 0
40                for c in range(a, b + 1):
41                    left += prefix[l][c]
42                    right += suffix[l + 1][c]
43
44                # a_c = chr(a + ord('a'))
45                # b_c = chr(b + ord('a'))
46                # curr = a_c + b_c
47                # if curr in queries: print(curr, l, (left, right))
48                if left == right: balanced[a][b] = l
49
50        ret = []
51        for i in range(len(queries)):
52            a = ord(queries[i][0]) - ord('a')
53            b = ord(queries[i][1]) - ord('a')
54            ret.append(balanced[a][b] if balanced[a][b] != inf else -1)
55
56        return ret