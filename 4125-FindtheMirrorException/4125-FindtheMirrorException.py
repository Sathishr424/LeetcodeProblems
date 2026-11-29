# Last updated: 11/29/2026, 10:39:48 AM
1class Solution:
2    def findMirrorException(self, nums: list[int]) -> int:
3        there = set(nums)
4
5        for num in nums:
6            if int(str(num)[::-1]) not in there: return num
7
8        return -1