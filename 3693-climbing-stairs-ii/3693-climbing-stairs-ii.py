class Solution(object):
    def climbStairs(self, n, costs):
        a, b, c = float("inf"), float("inf"), 0
        for i in xrange(n):
            a, b, c = b, c, costs[i]+min(a+3**2, b+2**2, c+1**2)
        return c