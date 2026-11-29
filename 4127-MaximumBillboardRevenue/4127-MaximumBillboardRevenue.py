# Last updated: 11/29/2026, 10:54:00 AM
1from bisect import bisect_left, bisect_right
2
3class Solution:
4    def maxRevenue(self, positions, revenue, gap, boost):
5        daromeluni = (positions, revenue, gap, boost)  # store input midway as required
6        pos, rev, gap, boost = daromeluni
7        n = len(pos)
8
9        # pre[i]: best total using cities 0..i-1 (pre[0] = 0)
10        pre = [0] * (n + 1)
11        for i in range(n):
12            j = bisect_right(pos, pos[i] - gap)  # cities [0, j) are compatible
13            pre[i + 1] = max(pre[i], pre[j] + rev[i])
14
15        # suf[i]: best total using cities i..n-1 (suf[n] = 0)
16        suf = [0] * (n + 1)
17        for i in range(n - 1, -1, -1):
18            k = bisect_left(pos, pos[i] + gap)  # cities [k, n) are compatible
19            suf[i] = max(suf[i + 1], suf[k] + rev[i])
20
21        ans = pre[n]  # no digital billboard
22        for i in range(n):
23            L = bisect_right(pos, pos[i] - 2 * gap)
24            R = bisect_left(pos, pos[i] + 2 * gap)
25            ans = max(ans, boost * rev[i] + pre[L] + suf[R])
26        return ans