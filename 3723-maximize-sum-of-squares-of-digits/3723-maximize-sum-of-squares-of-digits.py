class Solution(object):

    def maxSumOfSquares(self, num, sum):
        if sum > 9 * num:
            return ""

        q, r = divmod(sum, 9)

        if r > 0:
            return "9" * q + str(r) + "0" * (num - q - 1)
        return "9" * q + "0" * (num - q)