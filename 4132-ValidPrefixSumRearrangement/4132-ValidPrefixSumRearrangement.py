# Last updated: 12/5/2026, 10:40:24 PM
1class Solution:
2    def rearrangeArray(self, nums: list[int], k: int) -> list[int]:
3        n = len(nums)
4        nums.sort()
5        ret = [num for num in nums]
6        sum = 0
7        for i in range(n):
8            num = nums[i]
9            if sum + num == k:
10                if i == n-1: return []
11                if nums[n-1] == num and nums[0] == num: return []
12
13                if nums[n-1] == num:
14                    ret[i + 1] = ret[0]
15                    ret[0] = num
16                    return ret
17                else:
18                    ret[i] = ret[n-1]
19                    ret[n-1] = num
20                    return ret
21            sum += num
22
23        return ret