# Last updated: 12/8/2026, 11:18:05 PM
1class Solution:
2    def sortArray(self, nums: list[int], pre: list[int], cost: list[int]) -> int:
3        m = len(pre)
4        sorted_arr = sorted(nums)
5
6        def isSorted(arr):
7            return arr == sorted_arr
8
9        def getKey(arr):
10            return ','.join([str(num) for num in arr])
11
12        for i in range(m):
13            if pre[i] == 1:
14                pre = pre[:i] + pre[i+1:]
15                cost = cost[:i] + cost[i+1:]
16                break
17
18        m = len(pre)
19
20        stack = [(0, nums[:])]
21        dis = defaultdict(lambda: inf)
22        while stack:
23            c, arr = heappop(stack)
24            if isSorted(arr): return c
25
26            for i in range(m):
27                window = pre[i]
28                new_arr = arr[:window][::-1] + arr[window:]
29                key = getKey(new_arr)
30                if c + cost[i] < dis[key]:
31                    heappush(stack, (c + cost[i], new_arr))
32                    dis[key] = c + cost[i]
33
34        return -1