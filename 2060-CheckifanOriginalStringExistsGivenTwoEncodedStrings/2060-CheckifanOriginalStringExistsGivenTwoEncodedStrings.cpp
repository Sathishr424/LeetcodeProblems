// Last updated: 12/21/2026, 4:40:22 PM
1class Solution {
2public:
3    bool possiblyEquals(string s1, string s2) {
4        const int n = s1.length();
5        const int m = s2.length();
6
7        map<tuple<long long, int, int, bool>, bool> memo;
8        function<bool(long long, int, int, bool)> rec = [&](long long num1, int i, int j, bool alt) -> bool {
9            auto key = make_tuple(num1, i, j, alt);
10            if (memo.count(key)) return memo[key];
11
12            string& a = alt ? s2 : s1;
13            string& b = alt ? s1 : s2;
14            if (num1 == 0) {
15                if (i == a.length() && j == b.length()) return true;
16                if (i == a.length() || j == b.length()) return false;
17                
18                if (!(a[i] >= '0' && a[i] <= '9') && !(b[j] >= '0' && b[j] <= '9')) {
19                    if (a[i] == b[j]) return rec(0, i+1, j+1, alt);
20                    memo[key] = false;
21                    return false;
22                }
23            }
24
25            if (j < b.length()) {
26                if (b[j] >= '0' && b[j] <= '9') {
27                    if ((b[j] - '0') <= num1 && rec(num1 - (b[j] - '0'), i, j+1, alt)) return true;
28                } else if (num1 > 0 && rec(num1 - 1, i, j+1, alt)) return true;
29            }
30
31            if (i < a.length() && a[i] >= '0' && a[i] <= '9' && rec(num1 * 10 + (a[i] - '0'), i + 1, j, alt)) return true;
32
33            long long num2 = 0;
34            while (j < b.length() && b[j] >= '0' && b[j] <= '9') {
35                num2 = num2 * 10 + (b[j] - '0');
36                if (num2 > num1 && rec(num2 - num1, j + 1, i, !alt)) return true;
37                j++;
38            }
39
40            memo[key] = false;
41            return false;
42        };
43
44        return rec(0, 0, 0, false);
45    }
46};