class Solution(object):
    def digitSum(self, s, k):

        while len(s) > k:
            s = "".join(map(str, (sum(map(int, s[i:i+k])) for i in xrange(0, len(s), k))))
        return s