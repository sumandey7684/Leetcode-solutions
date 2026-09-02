class Solution(object):
    def uniformArray(self, nums1):
        even=any(x%2==0 for x in nums1)
        odd=any(x%2 for x in nums1)
        return not (even and odd) or len(nums1)>1