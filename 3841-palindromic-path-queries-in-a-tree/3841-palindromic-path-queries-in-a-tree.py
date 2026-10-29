class Solution:
    def palindromePath(self, n, edges, s, queries):
        adj = [[] for _ in range(n)]
        for u, v in edges:
            adj[u].append(v)
            adj[v].append(u)

        # 1. Euler tour, parent, depth, and initial root-path XOR masks.
        parent = [-1] * n
        depth = [0] * n
        tin = [0] * n
        tout = [0] * n
        root_mask = [0] * n
        order = []
        timer = 0

        stack = [(0, -1, 0)]

        while stack:
            u, p, state = stack.pop()

            if state == 0:
                parent[u] = p
                tin[u] = timer
                timer += 1
                order.append(u)

                root_mask[u] = (
                    (root_mask[p] if p != -1 else 0)
                    ^ (1 << (ord(s[u]) - 97))
                )

                stack.append((u, p, 1))

                for v in adj[u]:
                    if v != p:
                        depth[v] = depth[u] + 1
                        stack.append((v, u, 0))
            else:
                tout[u] = timer

        # 2. Subtree sizes and heavy children.
        size = [1] * n
        heavy = [-1] * n

        for u in reversed(order):
            p = parent[u]

            if p != -1:
                size[p] += size[u]

                if heavy[p] == -1 or size[u] > size[heavy[p]]:
                    heavy[p] = u

        # 3. Heavy-light decomposition: assign chain heads.
        head = [0] * n
        chains = [(0, 0)]

        while chains:
            u, h = chains.pop()

            while u != -1:
                head[u] = h

                for v in adj[u]:
                    if parent[v] == u and v != heavy[u]:
                        chains.append((v, v))

                u = heavy[u]

        # 4. LCA in O(log n).
        def lca(u, v):
            while head[u] != head[v]:
                if depth[head[u]] > depth[head[v]]:
                    u = parent[head[u]]
                else:
                    v = parent[head[v]]

            return u if depth[u] < depth[v] else v

        # 5. Fenwick tree for range-XOR updates and point queries.
        bit = [0] * (n + 1)

        def add(i, value):
            i += 1

            while i <= n:
                bit[i] ^= value
                i += i & -i

        def point_query(i):
            result = 0
            i += 1

            while i > 0:
                result ^= bit[i]
                i -= i & -i

            return result

        chars = list(s)
        answer = []

        # 6. Process updates and path queries.
        for q in queries:
            parts = q.split()

            if parts[0] == "update":
                u = int(parts[1])
                c = parts[2]

                if chars[u] == c:
                    continue

                delta = (
                    (1 << (ord(chars[u]) - 97))
                    ^ (1 << (ord(c) - 97))
                )

                # Changing u affects root-path masks of its subtree.
                add(tin[u], delta)

                if tout[u] < n:
                    add(tout[u], delta)

                chars[u] = c

            else:
                u = int(parts[1])
                v = int(parts[2])

                w = lca(u, v)

                # Current root-to-node XOR masks.
                mask_u = root_mask[u] ^ point_query(tin[u])
                mask_v = root_mask[v] ^ point_query(tin[v])

                # XOR both paths and include the LCA exactly once.
                mask = (
                    mask_u
                    ^ mask_v
                    ^ (1 << (ord(chars[w]) - 97))
                )

                # A palindrome permutation allows at most one
                # character with an odd frequency.
                answer.append((mask & (mask - 1)) == 0)

        return answer