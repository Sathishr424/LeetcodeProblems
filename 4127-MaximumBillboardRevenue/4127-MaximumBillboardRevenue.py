# Last updated: 11/29/2026, 10:41:21 AM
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
20            if can_boost:
21                ans = max(ans, rec(next_indexes_boost[index], 1, 1, 0) + revenue[index] * boost)
22            elif used == 0:
23                ans = max(ans, rec(next_indexes_boost[index], 0, 1, 1))
24
25            if can_assign:
26                ans = max(ans, rec(next_indexes[index], used, 1, 0) + revenue[index])
27                if used == 0:
28                    ans = max(ans, rec(next_indexes_boost[index], used, 1, 1) + revenue[index])
29
30            return ans
31
32        ans = rec(0, 0, 1, 1)
33        rec.cache_clear()
34        return ans