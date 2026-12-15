# Last updated: 12/15/2026, 1:37:54 PM
1class Solution:
2    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
3        m = len(land)
4        n = len(land[0])
5        area = m * n
6
7        parents = [i for i in range(area)]
8        sizes = [1] * area
9        top_left = [i for i in range(area)]
10        bottom_right = [i for i in range(area)]
11
12        def find(x):
13            if x != parents[x]:
14                parents[x] = find(parents[x])
15            return parents[x]
16
17        def union(x, y):
18            x = find(x)
19            y = find(y)
20
21            if x == y: return False
22            if sizes[y] > sizes[x]:
23                x, y = y, x
24
25            parents[y] = x
26            sizes[x] += sizes[y]
27            top_left[x] = min(top_left[x], top_left[y])
28            bottom_right[x] = max(bottom_right[x], bottom_right[y])
29            return True
30
31        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
32        for i in range(m):
33            for j in range(n):
34                pos = i * n + j
35                if land[i][j] == 0:
36                    parents[pos] = -1
37                    continue
38                
39                for i2, j2 in directions:
40                    i2 += i
41                    j2 += j
42
43                    if 0 <= i2 < m and 0 <= j2 < n and land[i2][j2] == 1:
44                        pos2 = i2 * n + j2
45                        union(pos, pos2)
46
47        def getRowColumnFromPos(pos):
48            return pos // n, pos % n
49
50        added = set()
51        ret = []
52        for i in range(area):
53            if parents[i] == -1: continue
54            p = find(i)
55            if p in added: continue
56            added.add(p)
57            top = top_left[p]
58            bottom = bottom_right[p]
59
60            ret.append(getRowColumnFromPos(top) + getRowColumnFromPos(bottom))
61
62        return ret