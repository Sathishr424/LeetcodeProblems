# Last updated: 12/13/2026, 10:14:24 AM
1class Solution:
2    def balancedSplits(self, s: str, queries: list[str]) -> list[int]:
3        n = len(s)
4        alp_s = [ord(c) - ord('a') for c in s]
5        balanced = {}
6        combinations = set(queries)
7
8        prefix = [[0] * 26 for _ in range(n)]
9        suffix = [[0] * 26 for _ in range(n + 1)]
10        for i in range(n):
11            for a in range(26):
12                prefix[i][a] = prefix[i-1][a]
13            prefix[i][alp_s[i]] = 1
14
15        for i in range(n-1, -1, -1):
16            for a in range(26):
17                suffix[i][a] = suffix[i+1][a]
18            suffix[i][alp_s[i]] = 1
19
20        for curr in combinations:
21            a = ord(curr[0]) - ord('a')
22            b = ord(curr[1]) - ord('a')
23
24            l = 0
25            r = n-2
26
27            while l < r:
28                mid = (l + r) // 2
29
30                left = 0
31                right = 0
32                for c in range(a, b + 1):
33                    left += prefix[mid][c]
34                    right += suffix[mid + 1][c]
35
36                if left >= right:
37                    r = mid
38                else:
39                    l = mid + 1
40
41            left = 0
42            right = 0
43            for c in range(a, b + 1):
44                left += prefix[l][c]
45                right += suffix[l + 1][c]
46
47            if left == right: balanced[curr] = l
48            else: balanced[curr] = -1
49
50        ret = []
51        for q in queries:
52            ret.append(balanced[q])
53
54        return ret