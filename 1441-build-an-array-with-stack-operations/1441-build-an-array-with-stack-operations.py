class Solution(object):
    def buildArray(self, target, n):
        res = []
        cur = 1
        for x in target:
            while cur < x:
                res.append("Push")
                res.append("Pop")
                cur += 1
            res.append("Push")
            cur += 1
        return res