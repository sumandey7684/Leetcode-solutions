class Solution(object):
    def maximumSaleItems(self, items, budget):

        MAX_F = 1500
        freq = [0] * (MAX_F + 1)
        min_price = float('inf')
        
        for f, p in items:
            freq[f] += 1
            if p < min_price:
                min_price = p
                
        first_gain = [0] * (MAX_F + 1)
        for f in range(1, MAX_F + 1):
            if freq[f]:
                for multiple in range(f, MAX_F + 1, f):
                    first_gain[f] += freq[multiple]
                    
        dp = [0] * (budget + 1)
        for f, p in items:
            if p <= budget:
                gain = first_gain[f]
                for b in range(budget, p - 1, -1):
                    if dp[b - p] + gain > dp[b]:
                        dp[b] = dp[b - p] + gain
                        
        return max(dp[b] + (budget - b) // min_price for b in range(budget + 1))