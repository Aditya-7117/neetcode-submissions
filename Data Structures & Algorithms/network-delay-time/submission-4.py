class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        edges = defaultdict(list)
        for s, d, t in times:
            edges[s].append([d, t])
        visit = set()
        minHeap = [(0, k)]
        time = 0
        while minHeap:
            wt, node = heapq.heappop(minHeap)
            if node in visit:
                continue
            
            visit.add(node)
            time = max(time, wt)

            for d, t in edges[node]:
                if d not in visit:
                    heapq.heappush(minHeap, [wt + t, d])
                
        return time if len(visit) == n else -1