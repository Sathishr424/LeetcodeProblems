# Last updated: 12/13/2026, 10:13:37 AM
1class Solution:
2    def countPairs(self, nums: list[int], d: int) -> int:
3        n = len(nums)
4        d_sums = [0] * n
5        pairs = defaultdict(list)
6
7        for i in range(n):
8            s = sum([int(d) for d in str(nums[i])])
9            d_sums[i] = s
10            pairs[s].append(i)
11
12        ans = 0
13        for index in range(n):
14            curr = pairs[d_sums[index]]
15            next_index = bisect_left(curr, index + d)
16            ans += len(curr) - next_index
17
18        return ans