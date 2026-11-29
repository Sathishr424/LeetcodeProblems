# Last updated: 11/29/2026, 11:54:34 AM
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
14            return
15
16        left = index * 2 + 1
17        right = index * 2 + 2
18
19        mid = (l + r) // 2
20
21        self.build(left, l, mid)
22        self.build(right, mid + 1, r)
23
24        self.tree[index] = self.tree[left] + self.tree[right] + self.prefix_tree[right] * (mid - l + 1)
25        self.prefix_tree[index] = self.prefix_tree[left] + self.prefix_tree[right]
26
27    def query(self, index, l, r, left, right):
28        if l > right or r < left: return 0
29        
30        if l >= left and r <= right: 
31            return self.tree[index] + self.prefix_tree[index] * (l - left)
32
33        mid = (l + r) // 2
34        return self.query(index * 2 + 1, l, mid, left, right) + self.query(index * 2 + 2, mid + 1, r, left, right)
35
36    def update(self, index, l, r, update_index, value):
37        if l == r:
38            self.tree[index] = value
39            self.prefix_tree[index] = value
40            return
41
42        mid = (l + r) // 2
43        left = index * 2 + 1
44        right = index * 2 + 2
45
46        if update_index <= mid:
47            self.update(left, l, mid, update_index, value)
48        else:
49            self.update(right, mid + 1, r, update_index, value)
50
51        self.prefix_tree[index] = self.prefix_tree[left] + self.prefix_tree[right]
52        self.tree[index] = self.tree[left] + self.tree[right] + self.prefix_tree[right] * (mid - l + 1)
53        return self.tree[index]
54
55class Solution:
56    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
57        n = len(nums)
58        segTree = SegmentTree(nums)
59        ans = []
60
61        for a, b, c in queries:
62            if a == 1:
63                segTree.update(0, 0, n-1, b, c)
64            else:
65                ans.append(segTree.query(0, 0, n-1, b, c))
66
67        return ans