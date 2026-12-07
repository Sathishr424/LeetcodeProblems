# Last updated: 12/7/2026, 7:10:55 PM
1class Solution:
2    def minimumBuckets(self, hamsters: str) -> int:
3        n = len(hamsters)
4        ans = 0
5
6        prev_food = False
7        i = 0
8        while i < n:
9            if hamsters[i] == 'H' and not prev_food:
10                if i + 1 < n and hamsters[i+1] == '.':
11                    ans += 1
12                    i += 2
13                    prev_food = True
14                    continue
15                elif i > 0 and hamsters[i-1] == '.':
16                    ans += 1
17                else:
18                    return -1
19
20            i += 1
21            prev_food = False
22
23        return ans