from collections import deque

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        item_adj = [[] for _ in range(n)]
        item_deg = [0] * n
        group_adj = [set() for _ in range(m)]
        group_deg = [0] * m

        for curr, prevs in enumerate(beforeItems):
            g_curr = group[curr]
            for prev in prevs:
                item_adj[prev].append(curr)
                item_deg[curr] += 1
                g_prev = group[prev]
                if g_prev != g_curr and g_curr not in group_adj[g_prev]:
                    group_adj[g_prev].add(g_curr)
                    group_deg[g_curr] += 1

        def topo(adj, deg):
            q = deque(i for i, d in enumerate(deg) if d == 0)
            res = []
            while q:
                u = q.popleft()
                res.append(u)
                for v in adj[u]:
                    deg[v] -= 1
                    if deg[v] == 0:
                        q.append(v)
            return res if len(res) == len(deg) else []

        item_order = topo(item_adj, item_deg)
        group_order = topo(group_adj, group_deg)
        if not item_order or not group_order:
            return []

        buckets = [[] for _ in range(m)]
        for item in item_order:
            buckets[group[item]].append(item)

        return [item for g in group_order for item in buckets[g]]