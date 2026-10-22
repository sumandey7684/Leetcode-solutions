class Solution(object):
    def minOperations(self, nums):
        n = len(nums)
        ans = float('inf')

        idx0 = nums.index(0)

        if all(nums[(idx0 + i) % n] == i for i in xrange(n)):
            ans = min(ans, idx0, 2 + (n - idx0) % n)

        idx0_rev = n - 1 - idx0
        if all(nums[n - 1 - (idx0_rev + i) % n] == i for i in xrange(n)):
            ans = min(ans, 1 + min(idx0_rev, (n - idx0_rev) % n))

        return ans if ans != float('inf') else -1