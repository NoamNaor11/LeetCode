class KthLargest:

    def __init__(self, k: int, nums: list[int]):
        self.k = k
        self.heap = nums
        # Creating an minimum Queue in size K (dropping the elements who are smaller the the rest of the K)
        heapq.heapify(self.heap)
        while len(self.heap) > self.k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        # if the queue isn't full yet, just add the value, o.w add and drop the smallest
        if len(self.heap) < self.k:
            heapq.heappush(self.heap, val)
        else:
            heapq.heappush(self.heap, val)
            heapq.heappop(self.heap)
        # The smallest element (the root) represents the K-th largest element
        return self.heap[0]
        


# Your KthLargest object will be instantiated and called as such:
# obj = KthLargest(k, nums)
# param_1 = obj.add(val)