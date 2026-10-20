class Solution:
    def sortableIntegers(self, nums):
        n, ans = len(nums), 0
        s = sorted(nums)

        for k in range(1, n + 1):
            if n % k:
                continue
            for i in range(0, n, k):
                b = nums[i:i+k]
                if sorted(b) != s[i:i+k] or sum(b[j] > b[(j+1) % k] for j in range(k)) > 1:
                    break
            else:
                ans += k

        return ans