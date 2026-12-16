import heapq


class Solution(object):
    def minInterval(self, intervals, queries):
        intervals.sort()
        sorted_queries = sorted((q, i) for i, q in enumerate(queries))
        res = [-1] * len(queries)
        heap = []
        idx = 0
        n = len(intervals)

        for q, orig_idx in sorted_queries:
            while idx < n and intervals[idx][0] <= q:
                l, r = intervals[idx]
                heapq.heappush(heap, (r - l + 1, r))
                idx += 1
            while heap and heap[0][1] < q:
                heapq.heappop(heap)
            if heap:
                res[orig_idx] = heap[0][0]

        return res