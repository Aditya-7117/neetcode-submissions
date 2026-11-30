class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        minHeap = []
        output = []
    
        for x, y in points:
            minHeap.append((x ** 2 + y ** 2, [x, y]))
        
        heapq.heapify(minHeap)

        while len(output) < k:
            dist, index = heapq.heappop(minHeap)
            output.append(index)

        return output
