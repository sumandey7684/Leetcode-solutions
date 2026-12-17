class Solution(object):
    def longestArithmetic(self, nums):
        n = len(nums)
        L = [2] * n
        L[0] = 1
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                L[i] = L[i - 1] + 1

        R = [2] * n
        R[n - 1] = 1
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                R[i] = R[i + 1] + 1

        ans = max(max(L), max(R))
        if ans < n:
            ans += 1

        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]
            if diff % 2 == 0:
                d = diff // 2
                left = 1
                if i >= 2 and nums[i - 1] - nums[i - 2] == d:
                    left = L[i - 1]
                right = 1
                if i + 2 < n and nums[i + 2] - nums[i + 1] == d:
                    right = R[i + 1]
                if left + right + 1 > ans:
                    ans = left + right + 1

        return ans