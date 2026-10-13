class Solution(object):

  def maxAlternatingSum(self, nums):
    sq = sorted(x * x for x in nums)
    k = len(sq) // 2
    return sum(sq[k:]) - sum(sq[:k])