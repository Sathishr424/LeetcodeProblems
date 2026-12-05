# Last updated: 12/5/2026, 10:39:54 PM
1class Solution:
2    def candyDistribution(self, numAdults: int, numChildren: int) -> int:
3        numChildren += 1
4        time = 0
5        while numChildren > 0:
6            numChildren -= min(numChildren, 8)
7            if numAdults < 4:
8                numChildren -= min(numChildren, 4 - numAdults)
9                numAdults = 0
10            else:
11                numAdults -= 4
12            time += 5
13
14        return time - 5