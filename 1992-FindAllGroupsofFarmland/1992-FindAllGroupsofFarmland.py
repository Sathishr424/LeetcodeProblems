# Last updated: 12/15/2026, 2:02:28 PM
1class Solution:
2    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
3        m = len(land)
4        n = len(land[0])
5
6        directions = [(-1, 0), (0, 1), (1, 0), (0, -1)]
7        def dfs(r, c):
8            land[r][c] = -1
9            bottom_right = r * n + c
10            for i2, j2 in directions:
11                i2 += r
12                j2 += c
13
14                if 0 <= i2 < m and 0 <= j2 < n and land[i2][j2] == 1:
15                    bottom_right = max(bottom_right, dfs(i2, j2))
16
17            return bottom_right
18
19        ret = []
20        for i in range(m):
21            for j in range(n):
22                if land[i][j] == 1:
23                    bottom_right = dfs(i, j)
24                    ret.append([i, j, bottom_right // n, bottom_right % n])
25
26        return ret