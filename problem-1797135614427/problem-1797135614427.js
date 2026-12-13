// Last updated: 12/13/2026, 9:50:14 AM
1/**
2 * @param {string} s
3 * @param {string[]} queries
4 * @return {number[]}
5 */
6var balancedSplits = function(s, queries) {
7    const n = s.length;
8    const alp = new Int32Array(n);
9    for (let i = 0; i < n; i++) alp[i] = s.charCodeAt(i) - 97;
10
11    // -1 = no balanced split found (replaces Python's inf)
12    const balanced = Array.from({ length: 26 }, () => new Int32Array(26).fill(-1));
13
14    const left = new Int32Array(26);
15    const right = new Int32Array(26);
16
17    for (let a = 0; a < 26; a++) {
18        for (let b = a; b < 26; b++) {
19            left.fill(0);
20            right.fill(0);
21            let leftCnt = 0, rightCnt = 0;
22
23            for (let i = 0; i < n; i++) {
24                const c = alp[i];
25                if (c >= a && c <= b) {
26                    if (++right[c] === 1) rightCnt++;
27                }
28            }
29
30            for (let i = 0; i < n - 1; i++) {
31                const c = alp[i];
32                if (c >= a && c <= b) {
33                    if (++left[c] === 1) leftCnt++;
34                    if (--right[c] === 0) rightCnt--;
35                }
36                if (leftCnt === rightCnt) {
37                    balanced[a][b] = i;
38                    break;
39                }
40            }
41        }
42    }
43
44    const ret = new Array(queries.length);
45    for (let i = 0; i < queries.length; i++) {
46        const a = queries[i].charCodeAt(0) - 97;
47        const b = queries[i].charCodeAt(1) - 97;
48        ret[i] = balanced[a][b];
49    }
50    return ret;
51};