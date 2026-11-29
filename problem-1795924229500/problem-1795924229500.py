# Last updated: 11/29/2026, 9:20:29 AM
1class Solution:
2    def maxRevenue(self, positions: list[int], revenue: list[int], gap: int, boost: int) -> int:
3        n = len(positions)
4
5        next_indexes = [0] * n
6        next_indexes_boost = [0] * n
7        for i in range(n):
8            next_indexes[i] = bisect_left(positions, positions[i] + gap, lo=i)
9            next_indexes_boost[i] = bisect_left(positions, positions[i] + gap * 2, lo=i)
10
11        # print(next_indexes)
12        # print(next_indexes_boost)
13
14        @cache
15        def rec(index, used, can_assign, can_boost):
16            if index >= n: return 0
17
18            ans = rec(index + 1, used, can_assign, can_boost)
19            ans = max(ans, rec(next_indexes[index], used, 1, can_boost))
20            if used == 0:
21                ans = max(ans, rec(next_indexes_boost[index], 0, 1, 1))
22
23            if can_boost:
24                ans = max(ans, rec(next_indexes_boost[index], 1, 1, 0) + revenue[index] * boost)
25
26            if can_assign:
27                ans = max(ans, rec(next_indexes[index], used, 1, 0) + revenue[index])
28                if used == 0:
29                    ans = max(ans, rec(next_indexes_boost[index], used, 1, 1) + revenue[index])
30
31            return ans
32
33        ans = rec(0, 0, 1, 1)
34        rec.cache_clear()
35        return ans