# Last updated: 12/21/2026, 3:47:56 PM
1class Solution:
2    def possiblyEquals(self, s1: str, s2: str) -> bool:
3        n = len(s1)
4        m = len(s2)
5        digits = '01234567890'
6        # l3a
7        # 23
8        
9        @cache
10        def rec(num, x, y, alt):
11            if num == 0: 
12                if not alt:
13                    if x == n and y == m: return True
14                    if x == n or y == m: return False
15                else:
16                    if x == m and y == n: return True
17                    if x == m or y == n: return False
18            
19            if alt:
20                a = s2
21                b = s1
22            else:
23                a = s1
24                b = s2
25            
26            # print(num, (x, y), a[x:], b[y:])
27
28            if num == 0 and a[x] not in digits and b[y] not in digits: 
29                if a[x] != b[y]: return False
30                return rec(0, x+1, y+1, alt)
31
32            j = 0
33            num2 = 0
34            while y + j < len(b) and b[y + j] in digits:
35                num2 = num2 * 10 + int(b[y + j])
36                if num >= num2:
37                    if rec(num - num2, x, y + j + 1, alt): return True
38                elif rec(num2 - num, y + j + 1, x, not alt): return True
39                j += 1
40
41            num2 = 0
42            if y < len(b):
43                if b[y] in digits:
44                    num2 = int(b[y])
45                    if num >= num2:
46                        if rec(num - num2, x, y + 1, alt): return True
47                    elif rec(num2 - num, y + 1, x, not alt): return True
48                else:
49                    num2 += 1
50                    if num >= num2 and rec(num - num2, x, y + 1, alt): return True
51
52            if x < len(a) and a[x] in digits:
53                num = num * 10 + int(a[x])
54                if rec(num, x + 1, y, alt): return True
55
56            return False
57
58        ans = rec(0, 0, 0, False)
59        rec.cache_clear()
60        return ans