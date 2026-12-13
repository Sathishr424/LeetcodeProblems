# Last updated: 12/13/2026, 10:13:12 AM
1N = 102
2is_prime = [1] * N
3is_prime[0] = 0
4is_prime[1] = 0
5
6for i in range(2, int(N ** 0.5) + 1):
7    if not is_prime[i]: continue
8    for j in range(i * i, N, i):
9        is_prime[j] = 0
10
11class Solution:
12    def longestGoodSubsequence(self, nums: list[int]) -> int:
13        n = len(nums)
14
15        prev = 0
16        ans = 1
17        for i in range(1, n):
18            if is_prime[i - prev]:
19                prev = i
20                ans += 1
21
22        return ans