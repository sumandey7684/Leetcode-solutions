class Solution(object):
    def minimumCost(self, cost1, cost2, costBoth, need1, need2):
        mn = min(need1, need2)
        mx = max(need1, need2)
        return mn*min(cost1+cost2, costBoth)+min((need1-mn)*cost1+(need2-mn)*cost2, (mx-mn)*costBoth)