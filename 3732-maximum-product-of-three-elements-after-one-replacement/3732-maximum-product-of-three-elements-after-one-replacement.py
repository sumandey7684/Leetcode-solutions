from heapq import nlargest

class Solution(object):
    def maxProduct(self, nums):
        a, b = nlargest(2, map(abs, nums))
        return a * b * 10**5