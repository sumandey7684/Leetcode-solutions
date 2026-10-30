import heapq

class Solution:
    def shortestPath(self, n, edges, labels, k):
        if n == 1:
            return 0

        adj = [[] for _ in range(n)]
        for u, v, w in edges:
            adj[u].append((v, w))

        INF = 10**18
        dist = [[INF] * k for _ in range(n)]

        dist[0][0] = 0
        pq = [(0, 0, 1)]

        while pq:
            d, u, cnt = heapq.heappop(pq)

            if d != dist[u][cnt - 1]:
                continue

            if u == n - 1:
                return d

            ch = labels[u]

            for v, w in adj[u]:
                nc = cnt + 1 if ch == labels[v] else 1

                if nc <= k:
                    nd = d + w

                    if nd < dist[v][nc - 1]:
                        dist[v][nc - 1] = nd
                        heapq.heappush(pq, (nd, v, nc))

        return -1