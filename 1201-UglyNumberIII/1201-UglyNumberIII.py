# Last updated: 12/2/2026, 2:34:30 AM
1class Solution:
2    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
3        ab = lcm(a, b)
4        ac = lcm(a, c)
5        bc = lcm(b, c)
6        abc = lcm(a, b, c)
7
8        def getCnt(val):
9            return (val // a) + (val // b) + (val // c) - (val // ab) - (val // ac) - (val // bc) + (val // abc)
10
11        l = 1
12        r = min(a, b, c) * n
13
14        while l < r:
15            mid = (l + r) // 2
16
17            if getCnt(mid) >= n:
18                r = mid
19            else:
20                l = mid + 1
21
22        return l