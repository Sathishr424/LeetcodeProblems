# Last updated: 12/5/2026, 8:38:54 PM
1class Solution:
2    def longestMirrorSubsequence(self, nums: list[int]) -> int:
3        n = len(nums)
4
5        @cache
6        def rec2(index, rem, rem_window):
7            if rem == 0 and rem_window == 0: return True
8            if index == n: return False
9
10            return rec2(index + 1, rem, rem_window) or rec2(index + 1, rem - nums[index], rem_window - 1)
11
12        @cache
13        def rec(index, sum, window, used):
14            if index == n: return 1
15
16            ans = rec(index + 1, sum, window, used)
17            ans = max(ans, rec(index + 1, sum + nums[index], window + 1, True))
18
19            if used:
20                if rec2(index, sum, window):
21                    ans = max(ans, window * 2)
22                if rec2(index + 1, sum, window):
23                    ans = max(ans, window * 2 + 1)
24
25            return ans
26
27        ans = rec(0, 0, 0, False)
28        rec.cache_clear()
29        rec2.cache_clear()
30        return ans