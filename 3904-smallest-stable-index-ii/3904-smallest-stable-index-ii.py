class Solution:
    def firstStableIndex(self, nums, k):
        n = len(nums)

        # suffix_min[i] = minimum value from i to n - 1
        suffix_min = [0] * n
        suffix_min[-1] = nums[-1]

        for i in range(n - 2, -1, -1):
            suffix_min[i] = min(nums[i], suffix_min[i + 1])

        # prefix maximum while scanning left to right
        max_so_far = nums[0]

        for i in range(n):
            if nums[i] > max_so_far:
                max_so_far = nums[i]

            if max_so_far - suffix_min[i] <= k:
                return i

        return -1