# Last updated: 11/29/2026, 11:28:25 AM
1class Union:
2    def __init__(self, n):
3        self.parents = [i for i in range(n)]
4        self.sizes = [1] * n
5
6    def find(self, x):
7        if x != self.parents[x]:
8            self.parents[x] = self.find(self.parents[x])
9
10        return self.parents[x]
11
12    def union(self, x, y):
13        x = self.find(x)
14        y = self.find(y)
15
16        if x == y: return True
17
18        if self.sizes[y] > self.sizes[x]:
19            x, y = y, x
20
21        self.sizes[x] += self.sizes[y]
22        self.parents[y] = x
23        
24        return False
25
26class Solution:
27    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
28        un = Union(n)
29        ans = []
30
31        for x, y in requests:
32            xp = un.find(x)
33            yp = un.find(y)
34            for a, b in restrictions:
35                if un.find(a) in [xp, yp] and un.find(b) in [xp, yp]:
36                    ans.append(False)
37                    break
38            else:
39                un.union(x, y)
40                ans.append(True)
41
42        return ans