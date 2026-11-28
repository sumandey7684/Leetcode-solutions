class Solution(object):
    def maximumSaleItems(self, items, budget):
        n = len(items)
        freq = [0] * (n + 1)
        min_price = min(p for _, p in items)
        
        for f, _ in items:
            freq[f] += 1
            
        mult = [0] * (n + 1)
        for f in range(1, n + 1):
            if freq[f]:
                for m in range(f, n + 1, f):
                    mult[f] += freq[m]
                    
        ans = 0
        for f, p in sorted(items, key=lambda x: x[1]):
            if p >= 2 * min_price:
                break
            take = min(mult[f] - 1, budget // p)
            if take > 0:
                ans += take * 2
                budget -= take * p
                
        return ans + budget // min_price