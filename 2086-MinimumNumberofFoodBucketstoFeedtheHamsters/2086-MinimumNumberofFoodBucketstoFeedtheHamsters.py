# Last updated: 12/7/2026, 7:11:52 PM
1class Solution:
2    def minimumBuckets(self, hamsters: str) -> int:
3        n = len(hamsters)
4        ans = 0
5
6        i = 0
7        while i < n:
8            if hamsters[i] == 'H':
9                if i + 1 < n and hamsters[i+1] == '.':
10                    ans += 1
11                    i += 2
12                    if i < n and hamsters[i] == 'H': i += 1
13                    continue
14                elif i > 0 and hamsters[i-1] == '.':
15                    ans += 1
16                else:
17                    return -1
18
19            i += 1
20
21        return ans