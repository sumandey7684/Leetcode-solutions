class Solution(object):
    def minimumCost(self, nums, cost, k):
        n = len(nums)
        pn = [0] * (n + 1)
        pc = [0] * (n + 1)
        for i in range(n):
            pn[i + 1] = pn[i] + nums[i]
            pc[i + 1] = pc[i] + cost[i]
        tot_c = pc[n]
        dp = [0] * (n + 1)
        hull = []
        head = 0
        for r in range(1, n + 1):
            m = -pc[r - 1]
            c = dp[r - 1] + k * (tot_c - pc[r - 1])
            while len(hull) - head >= 2:
                m1, c1 = hull[-2]
                m2, c2 = hull[-1]
                if (c2 - c1) * (m2 - m) >= (c - c2) * (m1 - m2):
                    hull.pop()
                else:
                    break
            hull.append((m, c))
            x = pn[r]
            while head + 1 < len(hull):
                m1, c1 = hull[head]
                m2, c2 = hull[head + 1]
                if m1 * x + c1 >= m2 * x + c2:
                    head += 1
                else:
                    break
            bm, bc = hull[head]
            dp[r] = pn[r] * pc[r] + bm * x + bc
        return dp[n]