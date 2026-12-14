# Last updated: 12/14/2026, 9:45:20 PM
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
29                width = row * 2 + 1
30                need = width // 2 + 1
31
32                if prefix[i][j] >= need and suffix[i][j] >= need:
33                    ans += row
34                    row += 1
35                else:
36                    row = min(prefix[i][j], suffix[i][j])
37                    ans += max(0, row - 1)
38
39        for j in range(n):
40            row = 0
41            for i in range(m-1, -1, -1):
42                width = row * 2 + 1
43                need = width // 2 + 1
44
45                if prefix[i][j] >= need and suffix[i][j] >= need:
46                    ans += row
47                    row += 1
48                else:
49                    row = min(prefix[i][j], suffix[i][j])
50                    ans += max(0, row - 1)
51
52        return ans