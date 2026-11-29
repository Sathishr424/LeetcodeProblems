# Last updated: 11/29/2026, 10:24:28 AM
1class SegmentTreePrefix:
2    def __init__(self, nums):
3        self.nums = nums
4        self.n = len(nums)
5        self.tree = [0] * (self.n * 4)
6        self.indexes = [0] * self.n
7
8        self.build(0, self.n-1, 0)
9    
10    def build(self, l, r, index):
11        if l == r:
12            self.indexes[l] = index
13            self.tree[index] = self.nums[l]
14            return self.tree[index]
15        
16        mid = (l + r) // 2
17        left = self.build(l, mid, index * 2 + 1)
18        right = self.build(mid + 1, r, index * 2 + 2)
19
20        self.tree[index] = left + right
21        return self.tree[index]
22    
23    def query(self, l, r, index, left, right):
24        if l > right or r < left:
25            return 0
26        
27        if l >= left and r <= right:
28            return self.tree[index]
29        
30        mid = (l + r) // 2
31
32        return self.query(l, mid, index * 2 + 1, left, right) + self.query(mid + 1, r, index * 2 + 2, left, right)
33    
34    def update(self, index, new_val):
35        index = self.indexes[index]
36        self.tree[index] = new_val
37
38        while index:
39            index = (index - 1) // 2
40            self.tree[index] = self.tree[index * 2  + 1] + self.tree[index * 2 + 2]
41
42class SegmentTree:
43    def __init__(self, nums):
44        n = len(nums)
45        self.n = n
46        self.nums = nums
47        self.tree = [0] * (n * 4)
48        self.prefix_tree = SegmentTreePrefix(self.nums)
49        self.prefix = [0]
50        for num in nums:
51            self.prefix.append(self.prefix[-1] + num)
52        self.build(0, 0, n-1)
53
54    def prefix_query(self, l, r):
55        return self.prefix_tree.query(0, self.n-1, 0, l, r)
56
57    def build(self, index, l, r):
58        if l == r:
59            self.tree[index] = self.nums[l]
60            return self.tree[index]
61
62        mid = (l + r) // 2
63        left = self.build(index * 2 + 1, l, mid)
64        right = self.build(index * 2 + 2, mid + 1, r)
65
66        self.tree[index] = left + right + (self.prefix[r + 1] - self.prefix[mid + 1]) * (mid - l + 1)
67        return self.tree[index]
68
69    def query(self, index, l, r, left, right):
70        if l > right or r < left: return 0
71        
72        if l >= left and r <= right: 
73            return self.tree[index] + self.prefix_query(l, r) * (l - left)
74
75        mid = (l + r) // 2
76        return self.query(index * 2 + 1, l, mid, left, right) + self.query(index * 2 + 2, mid + 1, r, left, right)
77
78    def update(self, index, l, r, update_index):
79        if l == r:
80            self.tree[index] = self.nums[update_index]
81            return self.tree[index]
82
83        mid = (l + r) // 2
84
85        if update_index <= mid:
86            left = self.update(index * 2 + 1, l, mid, update_index)
87            self.tree[index] = left + self.tree[index * 2 + 2] + self.prefix_query(mid + 1, r) * (mid - l + 1)
88        else:
89            right = self.update(index * 2 + 2, mid + 1, r, update_index)
90            self.tree[index] = self.tree[index * 2 + 1] + right + self.prefix_query(mid + 1, r) * (mid - l + 1)
91
92        return self.tree[index]
93
94class Solution:
95    def rangeWeightedSum(self, nums: list[int], queries: list[list[int]]) -> list[int]:
96        n = len(nums)
97        segTree = SegmentTree(nums)
98        ans = []
99
100        for a, b, c in queries:
101            if a == 1:
102                nums[b] = c
103                segTree.prefix_tree.update(b, c)
104                segTree.update(0, 0, n-1, b)
105            else:
106                ans.append(segTree.query(0, 0, n-1, b, c))
107
108        return ans
109
110