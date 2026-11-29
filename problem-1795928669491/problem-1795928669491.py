# Last updated: 11/29/2026, 10:34:29 AM
1class SegmentTree:
2    def __init__(self, nums):
3        n = len(nums)
4        self.n = n
5        self.nums = nums
6        self.tree = [0] * (n * 4)
7        self.prefix_tree = [0] * (n * 4)
8        self.build(0, 0, n-1)
9
10    def build(self, index, l, r):
11        if l == r:
12            self.tree[index] = self.nums[l]
13            self.prefix_tree[index] = self.nums[l]
14            return self.tree[index]
15
16        mid = (l + r) // 2
17        left = self.build(index * 2 + 1, l, mid)
18        right = self.build(index * 2 + 2, mid + 1, r)
19
20        self.tree[index] = left + right + self.prefix_tree[index * 2 + 2] * (mid - l + 1)
21        self.prefix_tree[index] = self.prefix_tree[index * 2 + 1] + self.prefix_tree[index * 2 + 2]
22        return self.tree[index]
23
24    def query(self, index, l, r, left, right):
25        if l > right or r < left: return 0
26        
27        if l >= left and r <= right: 
28            return self.tree[index] + self.prefix_tree[index] * (l - left)
29
30        mid = (l + r) // 2
31        return self.query(index * 2 + 1, l, mid, left, right) + self.query(index * 2 + 2, mid + 1, r, left, right)
32
33    def update(self, index, l, r, update_index, value):
34        if l == r:
35            self.tree[index] = value
36            self.prefix_tree[index] = value
37            return self.tree[index]
38
39        mid = (l + r) // 2
40
41        if update_index <= mid:
42            left = self.update(index * 2 + 1, l, mid, update_index, value)
43            right = self.tree[index * 2 + 2]
44        else:
45            left = self.tree[index * 2 + 1]
46            right = self.update(index * 2 + 2, mid + 1, r, update_index, value)
47
48        self.prefix_tree[index] = self.prefix_tree[index * 2 + 1] + self.prefix_tree[index * 2 + 2]
49        self.tree[index] = left + right + self.prefix_tree[index * 2 + 2] * (mid - l + 1)
50        return self.tree[index]
51
52class Solution:
53    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
54        n = len(nums)
55        segTree = SegmentTree(nums)
56        ans = []
57
58        for a, b, c in queries:
59            if a == 1:
60                segTree.update(0, 0, n-1, b, c)
61            else:
62                ans.append(segTree.query(0, 0, n-1, b, c))
63
64        return ans
65