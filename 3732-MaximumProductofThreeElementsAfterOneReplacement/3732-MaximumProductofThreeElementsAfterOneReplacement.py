# Last updated: 12/12/2026, 1:47:55 PM
1class Solution:
2    def maxProduct(self, nums: List[int]) -> int:
3        first = -1
4        second = -1
5
6        if abs(nums[0]) > abs(nums[1]):
7            first = nums[0]
8            second = nums[1]
9        else:
10            first = nums[1]
11            second = nums[0]
12
13        for i in range(2, len(nums)):
14            num = nums[i]
15            if abs(num) >= abs(first):
16                second = first
17                first = num
18            elif abs(num) > abs(second):
19                second = num
20
21        return abs(first) * abs(second) * (10**5)