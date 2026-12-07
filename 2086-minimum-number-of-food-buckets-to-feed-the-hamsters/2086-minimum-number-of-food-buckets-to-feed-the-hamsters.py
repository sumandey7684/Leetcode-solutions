class Solution(object):
    def minimumBuckets(self, s):
        if 'HHH' in s or s.startswith('HH') or s.endswith('HH') or s == 'H':
            return -1
        return s.count('H') - s.count('H.H')