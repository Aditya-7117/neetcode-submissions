class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = defaultdict(list)

        for u, v, t in times:
            edges[u].append((v, t))
        minHeap = [(0, k)]
        time = 0
        visit = set()
        while minHeap:
            wt, node = heapq.heappop(minHeap)
            if node in visit:
                continue
            visit.add(node)
            time = max(time, wt)
            for v, t in edges[node]:
                if v not in visit:
                    heapq.heappush(minHeap,(t + wt, v))
        return time if len(visit) == n else -1
                


        