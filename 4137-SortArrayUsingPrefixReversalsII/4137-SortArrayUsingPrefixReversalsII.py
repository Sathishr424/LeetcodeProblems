# Last updated: 12/8/2026, 11:16:24 PM
1class Solution:
2    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
3        n = len(nums)
4        m = len(pre)
5        sorted_arr = sorted(nums)
6
7        def isSorted(arr):
8            return arr == sorted_arr
9
10        def getKey(arr):
11            return ','.join([str(num) for num in arr])
12
13        stack = [(0, nums[:])]
14        dis = defaultdict(lambda: inf)
15        while stack:
16            c, arr = heappop(stack)
17            if isSorted(arr): return c
18
19            for i in range(m):
20                if pre[i] == 1: continue
21                window = pre[i]
22                new_arr = arr[:window][::-1] + arr[window:]
23                key = getKey(new_arr)
24                if c + cost[i] < dis[key]:
25                    heappush(stack, (c + cost[i], new_arr))
26                    dis[key] = c + cost[i]
27
28        return -1