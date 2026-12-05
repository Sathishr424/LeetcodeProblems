# Last updated: 12/5/2026, 10:40:10 PM
1class Solution:
2    def decryptMessage(self, s: str) -> str:
3        ret = []
4        for word in s.split(' '):
5            word, shift = word.split('#')
6            shift = int(shift)
7
8            curr = ""
9            for c in word:
10                curr += chr((ord(c) - ord('a') - shift) % 26 + ord('a'))
11            ret.append(curr)
12
13        return ' '.join(ret)