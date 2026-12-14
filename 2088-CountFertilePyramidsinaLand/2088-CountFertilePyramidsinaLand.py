# Last updated: 12/14/2026, 9:36:23 PM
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
26        def calcualte(add, start, condition):
27            nonlocal ans
28            for j in range(n):
29                row = 0
30                i = start
31                while condition(i):
32                    width = row * 2 + 1
33                    need = width // 2 + 1
34
35                    if prefix[i][j] >= need and suffix[i][j] >= need:
36                        row += 1
37                    else:
38                        ans += row * (row - 1) // 2
39                        row = min(prefix[i][j], suffix[i][j])
40                        substract = max(0, row - 1) * max(0, row - 2) // 2
41                        ans -= substract
42                    i += add
43                ans += row * (row - 1) // 2
44
45        calcualte(1, 0, lambda i: i < m)
46        calcualte(-1, m-1, lambda i: i >= 0)
47        return ans