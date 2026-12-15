# Last updated: 12/15/2026, 1:57:27 PM
1class Solution:
2    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
3        m = len(land)
4        n = len(land[0])
5        area = m * n
6
7        parents = [i for i in range(area)]
8        top_left = [i for i in range(area)]
9        bottom_right = [i for i in range(area)]
10
11        def find(x):
12            if x != parents[x]:
13                parents[x] = find(parents[x])
14            return parents[x]
15
16        def union(x, y):
17            x = find(x)
18            y = find(y)
19
20            if x == y: return False
21
22            parents[y] = x
23            top_left[x] = min(top_left[x], top_left[y])
24            bottom_right[x] = max(bottom_right[x], bottom_right[y])
25            return True
26
27        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
28        for i in range(m):
29            for j in range(n):
30                pos = i * n + j
31                if land[i][j] == 0:
32                    parents[pos] = -1
33                    continue
34                
35                for i2, j2 in directions:
36                    i2 += i
37                    j2 += j
38
39                    if 0 <= i2 < m and 0 <= j2 < n and land[i2][j2] == 1:
40                        pos2 = i2 * n + j2
41                        union(pos, pos2)
42
43        def getRowColumnFromPos(pos):
44            return pos // n, pos % n
45
46        added = set()
47        ret = []
48        for i in range(area):
49            if parents[i] == -1: continue
50            p = find(i)
51            if p in added: continue
52            added.add(p)
53
54            ret.append(getRowColumnFromPos(top_left[p]) + getRowColumnFromPos(bottom_right[p]))
55
56        return ret