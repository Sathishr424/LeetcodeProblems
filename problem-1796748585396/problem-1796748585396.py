# Last updated: 12/8/2026, 10:19:45 PM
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
13        ranks = {}
14        for num in nums:
15            parents[num] = num
16            ranks[num] = 1
17
18        def find(x):
19            if parents[x] != x:
20                parents[x] = find(parents[x])
21            return parents[x]
22
23        def union(x, y):
24            x = find(x)
25            y = find(y)
26
27            if x == y: return False
28            if ranks[y] > ranks[x]:
29                x, y = y, x
30
31            parents[y] = x
32            ranks[x] += ranks[y]
33
34            return True
35
36        for i in range(half):
37            x = find(nums[i])
38            y = find(nums[n-i-1])
39
40            if union(x, y):
41                ans += 1
42
43        return ans