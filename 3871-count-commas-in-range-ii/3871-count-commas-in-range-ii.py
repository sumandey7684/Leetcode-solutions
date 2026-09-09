class Solution:
    def countCommas(self, n):
        return (
            max(0, min(n, 999999) - 999)
            + 2 * max(0, min(n, 999999999) - 999999)
            + 3 * max(0, min(n, 999999999999) - 999999999)
            + 4 * max(0, min(n, 999999999999999) - 999999999999)
            + 5 * max(0, n - 999999999999999)
        )