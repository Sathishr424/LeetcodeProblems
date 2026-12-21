// Last updated: 12/21/2026, 10:40:44 PM
1/**
2 * Note: The returned array must be malloced, assume caller calls free().
3*/
4
5
6int* nextGreaterElement(int* nums1, int n, int* nums2, int m, int* returnSize) {
7    *returnSize = n;
8    int *stack = malloc(sizeof(int) * m);
9    int index = -1;
10    int *greater = malloc(sizeof(int) * m);
11
12    for (int i=0; i<m; i++) {
13        greater[i] = -1;
14        while (index >= 0 && nums2[i] > nums2[stack[index]]) {
15            greater[stack[index]] = nums2[i];
16            index--;
17        }
18        stack[++index] = i;
19    }
20
21    int *ret = malloc(sizeof(int) * n);
22    for (int i=0; i<n; i++) {
23        for (int j=0; j<m; j++) {
24            if (nums1[i] == nums2[j]) {
25                ret[i] = greater[j];
26            }
27        }
28    }
29
30    return ret;
31}