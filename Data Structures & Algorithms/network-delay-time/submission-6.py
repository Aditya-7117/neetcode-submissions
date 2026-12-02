class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = defaultdict(list)

        for u, v, t in times:
            edges[u].append((v, t))
        
        minHeap = [(0, k)]
        time = 0
        visit = set()

        while minHeap:
            t1, s = heapq.heappop(minHeap)
            if s in visit:
                continue
            visit.add(s)
            time = max(time, t1)
            for v, t2 in edges[s]:
                if v not in visit:
                    heapq.heappush(minHeap, (t1 + t2, v))
        return time if len(visit) == n else -1
                

            