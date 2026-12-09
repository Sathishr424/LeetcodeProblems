# Last updated: 12/9/2026, 5:23:06 PM
1class Solution:
2    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
3        n = len(s)
4        m = len(sub)
5
6        can_replace = defaultdict(set)
7        for old, new in mappings:
8            can_replace[old].add(new)
9
10        for i in range(n-m+1):
11            for j in range(m):
12                if sub[j] != s[i+j] and (sub[j] not in can_replace or s[i+j] not in can_replace[sub[j]]):
13                    break
14            else:
15                return True
16        
17        return False