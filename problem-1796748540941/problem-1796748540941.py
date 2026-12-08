# Last updated: 12/8/2026, 10:19:00 PM
1class Solution:
2    def minOperations(self, nums: list[int]) -> int:
3        n = len(nums)
4        half = n // 2
5
6        ans = 0
7        indexes = []
8        for i in range(half):
9            if nums[i] != nums[n-i-1]:
10                indexes.append(i)
11
12        parents =  {}
13        for num in nums:
14            parents[num] = num
15
16        def find(x):
17            if parents[x] != x:
18                parents[x] = find(parents[x])
19            return parents[x]
20
21        def union(x, y):
22            x = find(x)
23            y = find(y)
24
25            if x == y: return False
26            parents[y] = x
27            return True
28
29        for i in range(half):
30            x = find(nums[i])
31            y = find(nums[n-i-1])
32
33            if union(x, y):
34                ans += 1
35
36        return ans