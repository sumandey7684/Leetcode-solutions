class Solution(object):
    def maximumElementAfterDecrementingAndRearranging(self, arr):

        arr.sort()
        result = 1
        for i in xrange(1, len(arr)):
            result = min(result+1, arr[i])
        return result