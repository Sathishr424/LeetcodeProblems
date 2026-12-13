# Last updated: 12/13/2026, 8:16:08 AM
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
11primes = []
12for i in range(N):
13    if is_prime[i]:
14        primes.append(i)
15
16class Solution:
17    def longestGoodSubsequence(self, nums: list[int]) -> int:
18        n = len(nums)
19
20        prev = 0
21        ans = 1
22        for i in range(1, n):
23            if is_prime[i - prev]:
24                prev = i
25                ans += 1
26
27        return ans
28