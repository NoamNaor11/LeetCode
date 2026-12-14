class Solution:
    def lastStoneWeight(self, stones: list[int]) -> int:
        for i in range(len(stones)):
            stones[i] = (- stones[i])
        heap = stones
        heapq.heapify(heap)
        
        while len(heap) > 1:
            # after (-) v1 is the Largest, v2 is the second largest
            v1 =  - heapq.heappop(heap)
            v2 =  - heapq.heappop(heap)

            if v1 > v2:
                v1 -= v2
                heapq.heappush(heap, -v1 )

        if not heap:
            return 0
        else:
            return - (heap[0])