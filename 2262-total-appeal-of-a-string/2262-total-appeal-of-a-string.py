class Solution(object):
    def appealSum(self, s):
        last = {}
        cur = ans = 0
        for i, c in enumerate(s):
            cur += i - last.get(c, -1)
            last[c] = i
            ans += cur
        return ans