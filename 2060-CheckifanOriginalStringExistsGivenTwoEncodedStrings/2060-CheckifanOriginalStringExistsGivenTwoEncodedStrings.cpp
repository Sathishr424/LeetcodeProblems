// Last updated: 12/21/2026, 4:40:12 PM
1class Solution {
2    string a, b; int n, m;
3    vector<vector<vector<char>>> memo;           // 0 = unknown, 1 = false, 2 = true
4    static bool dig(char c) { return c >= '0' && c <= '9'; }
5    bool go(int i, int j, int diff) {            // diff>0: s1 has unmatched wildcards
6        if (i == n && j == m) return diff == 0;
7        char &r = memo[i][j][diff + 1000];
8        if (r) return r == 2;
9        bool ok = false;
10        if (i < n && dig(a[i]))
11            for (int k = i, v = 0; !ok && k < n && dig(a[k]); ++k)
12                v = v * 10 + (a[k] - '0'), ok = go(k + 1, j, diff + v);
13        else if (j < m && dig(b[j]))
14            for (int k = j, v = 0; !ok && k < m && dig(b[k]); ++k)
15                v = v * 10 + (b[k] - '0'), ok = go(i, k + 1, diff - v);
16        else if (diff == 0) ok = i < n && j < m && a[i] == b[j] && go(i + 1, j + 1, 0);
17        else if (diff > 0)  ok = j < m && go(i, j + 1, diff - 1);
18        else                ok = i < n && go(i + 1, j, diff + 1);
19        r = ok ? 2 : 1;
20        return ok;
21    }
22public:
23    bool possiblyEquals(string s1, string s2) {
24        a = s1; b = s2; n = a.size(); m = b.size();
25        memo.assign(n + 1, vector<vector<char>>(m + 1, vector<char>(2001, 0)));
26        return go(0, 0, 0);
27    }
28};