# Last updated: 12/2/2026, 1:56:16 PM
1class Solution:
2    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
3        n = len(s)
4        parents = [i for i in range(n)]
5        ranks = [1] * n
6
7        def find(x):
8            if x != parents[x]:
9                parents[x] = find(parents[x])
10            return parents[x]
11    
12        def union(x, y):
13            x = find(x)
14            y = find(y)
15
16            if x == y: return 1
17            
18            if ranks[y] > ranks[x]:
19                x, y = y, x
20
21            ranks[x] += ranks[y]
22            parents[y] = x
23            return 0
24
25        for i, j in pairs:
26            union(i, j)
27
28        childs = [[] for _ in range(n)]
29        for i in range(n):
30            childs[find(i)].append(s[i])
31
32        for i in range(n):
33            childs[i].sort(reverse=True)
34
35        res = []
36        for i in range(n):
37            res.append(childs[find(i)].pop())
38
39        return ''.join(res)