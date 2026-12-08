# Last updated: 12/8/2026, 1:46:44 PM
1class Solution:
2    def minimumAverageDifference(self, nums: list[int]) -> int:
3        n = len(nums)
4        prefix = 0
5        suffix = sum(nums)
6
7        best = suffix // n + 1
8        best_index = n-1
9        for i in range(n-1):
10            prefix += nums[i]
11            suffix -= nums[i]
12
13            curr = abs(prefix // (i+1) - suffix // (n-i-1))
14            if curr < best:
15                best_index = i
16                best = curr
17
18        return best_index