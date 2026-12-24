class Solution(object):
    def findErrorNums(self, nums):
        dup = -1
        for x in nums:
            i = abs(x) - 1
            if nums[i] < 0:
                dup = abs(x)
            else:
                nums[i] = -nums[i]
        for i, x in enumerate(nums):
            if x > 0:
                return [dup, i + 1]