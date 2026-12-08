# Last updated: 12/8/2026, 10:22:01 PM
1class Solution:
2    def minOperations(self, nums: list[int]) -> int:
3        n = len(nums)
4
5        ans = 0
6        parents =  {}
7        for num in nums:
8            parents[num] = num
9
10        def find(x):
11            if parents[x] != x:
12                parents[x] = find(parents[x])
13            return parents[x]
14
15        def union(x, y):
16            x = find(x)
17            y = find(y)
18
19            if x == y: return False
20            parents[y] = x
21            return True
22
23        for i in range(n//2):
24            x = find(nums[i])
25            y = find(nums[n-i-1])
26
27            if union(x, y):
28                ans += 1
29
30        return ans