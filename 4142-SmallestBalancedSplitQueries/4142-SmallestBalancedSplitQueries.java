// Last updated: 12/13/2026, 10:03:59 AM
1import java.util.Arrays;
2
3class Solution {
4    public int[] balancedSplits(String s, String[] queries) {
5        int n = s.length();
6        int[] alp = new int[n];
7        for (int i = 0; i < n; i++) alp[i] = s.charAt(i) - 'a';
8
9        int[][] balanced = new int[26][26];
10        for (int[] row : balanced) Arrays.fill(row, -1);
11
12        // prefix[i][c] = 1 if letter c appears in s[0..i]
13        // suffix[i][c] = 1 if letter c appears in s[i..n-1]
14        int[][] prefix = new int[n][26];
15        int[][] suffix = new int[n + 1][26];
16
17        for (int i = 0; i < n; i++) {
18            if (i > 0) System.arraycopy(prefix[i - 1], 0, prefix[i], 0, 26);
19            prefix[i][alp[i]] = 1;
20        }
21        for (int i = n - 1; i >= 0; i--) {
22            System.arraycopy(suffix[i + 1], 0, suffix[i], 0, 26);
23            suffix[i][alp[i]] = 1;
24        }
25
26        for (int a = 0; a < 26; a++) {
27            for (int b = a; b < 26; b++) {
28                int l = 0, r = n - 2;
29
30                while (l < r) {
31                    int mid = (l + r) >>> 1;
32                    int left = 0, right = 0;
33                    for (int c = a; c <= b; c++) {
34                        left += prefix[mid][c];
35                        right += suffix[mid + 1][c];
36                    }
37                    if (left >= right) r = mid;
38                    else l = mid + 1;
39                }
40
41                int left = 0, right = 0;
42                for (int c = a; c <= b; c++) {
43                    left += prefix[l][c];
44                    right += suffix[l + 1][c];
45                }
46                if (left == right) balanced[a][b] = l;
47            }
48        }
49
50        int[] ret = new int[queries.length];
51        for (int i = 0; i < queries.length; i++) {
52            int a = queries[i].charAt(0) - 'a';
53            int b = queries[i].charAt(1) - 'a';
54            ret[i] = balanced[a][b];
55        }
56        return ret;
57    }
58}