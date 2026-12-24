class Solution(object):
    def smallerNumbersThanCurrent(self, nums):
        count = [0] * 101
        for x in nums:
            count[x] += 1
        for i in range(1, 101):
            count[i] += count[i - 1]
        return [0 if x == 0 else count[x - 1] for x in nums]