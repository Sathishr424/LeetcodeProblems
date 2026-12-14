# Last updated: 12/14/2026, 9:46:30 PM
1class Solution:
2    def countPyramids(self, grid: list[list[int]]) -> int:
3        m = len(grid)
4        n = len(grid[0])
5
6        prefix = [[0] * n for _ in range(m)]
7        suffix = [[0] * n for _ in range(m)]
8
9        for i in range(m):
10            left = 0
11            for j in range(n):
12                if grid[i][j] == 1:
13                    left += 1
14                else:
15                    left = 0
16                prefix[i][j] = left
17            right = 0
18            for j in range(n-1, -1, -1):
19                if grid[i][j] == 1:
20                    right += 1
21                else:
22                    right = 0
23                suffix[i][j] = right
24
25        ans = 0
26        for j in range(n):
27            row = 0
28            for i in range(m):
29                if prefix[i][j] > row and suffix[i][j] > row:
30                    ans += row
31                    row += 1
32                else:
33                    row = min(prefix[i][j], suffix[i][j])
34                    ans += max(0, row - 1)
35
36        for j in range(n):
37            row = 0
38            for i in range(m-1, -1, -1):
39                if prefix[i][j] > row and suffix[i][j] > row:
40                    ans += row
41                    row += 1
42                else:
43                    row = min(prefix[i][j], suffix[i][j])
44                    ans += max(0, row - 1)
45
46        return ans