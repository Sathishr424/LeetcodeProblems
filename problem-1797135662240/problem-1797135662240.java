// Last updated: 12/13/2026, 9:51:02 AM
1import java.util.Arrays;
2
3class Solution {
4    public int[] balancedSplits(String s, String[] queries) {
5        int n = s.length();
6        int[] alp = new int[n];
7        for (int i = 0; i < n; i++) alp[i] = s.charAt(i) - 'a';
8
9        // -1 = no balanced split found (replaces Python's inf)
10        int[][] balanced = new int[26][26];
11        for (int[] row : balanced) Arrays.fill(row, -1);
12
13        int[] left = new int[26];
14        int[] right = new int[26];
15
16        for (int a = 0; a < 26; a++) {
17            for (int b = a; b < 26; b++) {
18                Arrays.fill(left, 0);
19                Arrays.fill(right, 0);
20                int leftCnt = 0, rightCnt = 0;
21
22                for (int i = 0; i < n; i++) {
23                    int c = alp[i];
24                    if (c >= a && c <= b) {
25                        if (++right[c] == 1) rightCnt++;
26                    }
27                }
28
29                for (int i = 0; i < n - 1; i++) {
30                    int c = alp[i];
31                    if (c >= a && c <= b) {
32                        if (++left[c] == 1) leftCnt++;
33                        if (--right[c] == 0) rightCnt--;
34                    }
35                    if (leftCnt == rightCnt) {
36                        balanced[a][b] = i;
37                        break;
38                    }
39                }
40            }
41        }
42
43        int[] ret = new int[queries.length];
44        for (int i = 0; i < queries.length; i++) {
45            int a = queries[i].charAt(0) - 'a';
46            int b = queries[i].charAt(1) - 'a';
47            ret[i] = balanced[a][b];
48        }
49        return ret;
50    }
51}