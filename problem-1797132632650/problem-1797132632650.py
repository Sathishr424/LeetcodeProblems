# Last updated: 12/13/2026, 9:00:32 AM
1@cache
2def is_prime(n: int) -> bool:
3    if n < 2:
4        return False
5    if n < 4:
6        return True
7    if n % 2 == 0 or n % 3 == 0:
8        return False
9    i = 5
10    while i * i <= n:
11        if n % i == 0 or n % (i + 2) == 0:
12            return False
13        i += 6
14    return True
15
16class Solution:
17    def longestGoodSubsequence(self, nums: list[int]) -> int:
18        n = len(nums)
19
20        pairs = [[] for _ in range(n)]
21        for i in range(n):
22            for j in range(i + 1, n):
23                if is_prime(abs(nums[i] - nums[j])):
24                    pairs[i].append(j)
25
26        @cache
27        def rec(index):
28            if index == n: return 0
29            ans = 1
30            curr = pairs[index]
31            next_index = bisect_left(curr, index + 1)
32            for i in range(next_index, len(curr)):
33                ans = max(rec(curr[i]) + 1, ans)
34            return ans
35
36        ans = 0
37        for i in range(n):
38            ans = max(ans, rec(i))
39
40        rec.cache_clear()
41        is_prime.cache_clear()
42        return ans