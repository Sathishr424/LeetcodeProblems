// Last updated: 12/20/2026, 1:54:02 PM
1class Solution {
2public:
3    long long subArrayRanges(vector<int>& nums) {
4        const int n = nums.size();
5
6        auto getSum = [&]() -> long long {
7            vector<int> smallest_prefix(n, -1);
8            vector<int> smallest_suffix(n, n);
9    
10            vector<int> stack;
11            for (int i=0; i<n; i++) {
12                while (stack.size() > 0 && nums[stack.back()] > nums[i]) {
13                    smallest_suffix[stack.back()] = i;
14                    stack.pop_back();
15                }
16                stack.push_back(i);
17            }
18    
19            stack.clear();
20            for (int i=n-1; i>=0; i--) {
21                while (stack.size() > 0 && nums[stack.back()] >= nums[i]) {
22                    smallest_prefix[stack.back()] = i;
23                    stack.pop_back();
24                }
25                stack.push_back(i);
26            }
27    
28            long long ans = 0;
29            for (int i=0; i<n; i++) {
30                ans += 1LL * nums[i] * (i - smallest_prefix[i]) * (smallest_suffix[i] - i);
31                nums[i] = -nums[i];
32            }
33            return ans;
34        };
35
36        long long smallest_sum = getSum();
37        long long largest_sum = getSum();
38
39        return -largest_sum - smallest_sum;
40    }
41};