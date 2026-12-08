# Last updated: 12/8/2026, 6:59:04 PM
1class Solution:
2    def simulateArray(self, nums: list[int], k: int) -> list[int]:
3        n = len(nums)
4
5        updated = nums[:]
6        for _ in range(k):
7            for i in range(n):
8                if i > 0 and nums[i] > nums[i-1]:
9                    updated[i] += 1
10                if i + 1 < n and nums[i] <= nums[i+1]:
11                    updated[i] -= 1
12            nums = updated[:]
13
14        return updated