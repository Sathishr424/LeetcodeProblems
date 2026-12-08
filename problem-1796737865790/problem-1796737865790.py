# Last updated: 12/8/2026, 7:21:05 PM
1class Solution:
2    def minStepsToTarget(self, grid: list[list[int]], target: list[int]) -> int:
3        m = len(grid)
4        n = len(grid[0])
5
6        stack = []
7
8        for i in range(m):
9            if grid[i][0] & (1 << 3):
10                stack.append((1, i, 0))
11
12            if grid[i][n-1] & (1 << 1):
13                stack.append((1, i, n-1))
14
15        for j in range(n):
16            if grid[0][j] & (1 << 0):
17                stack.append((1, 0, j))
18
19            if grid[m-1][j] & (1 << 2):
20                stack.append((1, m-1, j))
21
22        heapify(stack)
23        DIR = [(-1, 0), (0, 1), (1, 0), (0, -1)]
24        dis = [[inf] * n for _ in range(m)]
25        while stack:
26            cost, i, j = heappop(stack)
27            if i == target[0] and j == target[1]: return cost
28
29            val = grid[i][j]
30            for bit in range(4):
31                if val & (1 << bit):
32                    i2 = i + DIR[bit][0]
33                    j2 = j + DIR[bit][1]
34                    if 0 <= i2 < m and 0 <= j2 < n and cost + 1 < dis[i2][j2]:
35                        dis[i2][j2] = cost + 1
36                        heappush(stack, (cost + 1, i2, j2))
37
38        return -1