# Last updated: 12/16/2026, 3:38:40 PM
1class Solution:
2    def longestSubarray(self, nums: List[int]) -> int:
3        n = len(nums)
4        if n == 1: return 1
5
6        suffix = [1] * n
7        for i in range(n-2, -1, -1):
8            if nums[i] <= nums[i + 1]:
9                suffix[i] = suffix[i+1] + 1
10
11        left = 1
12        best = suffix[1] + 1
13        for i in range(1, n - 1):
14            if nums[i-1] <= nums[i + 1]:
15                best = max(best, left + suffix[i + 1] + 1)
16
17            if nums[i] >= nums[i-1]:
18                left += 1
19            else:
20                left = 1
21
22            best = max(best, left + 1, suffix[i + 1] + 1)
23
24        return best