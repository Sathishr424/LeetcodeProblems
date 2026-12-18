# Last updated: 12/18/2026, 4:51:10 PM
1class Solution:
2    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
3        n = len(nums)
4
5        cost_prefix = [0]
6        for c in cost:
7            cost_prefix.append(cost_prefix[-1] + c)
8
9        prefix = [0]
10        for num in nums:
11            prefix.append(prefix[-1] + num)
12
13        @cache
14        def rec(index):
15            if index == n: return 0
16            best = inf
17            for i in range(index, n):
18                curr = rec(i + 1) + prefix[i + 1] * (cost_prefix[i + 1] - cost_prefix[index])
19                best = min(curr + (cost_prefix[n] - cost_prefix[index]) * k, best)
20
21            return best
22
23        ans = rec(0)
24        rec.cache_clear()
25        return ans