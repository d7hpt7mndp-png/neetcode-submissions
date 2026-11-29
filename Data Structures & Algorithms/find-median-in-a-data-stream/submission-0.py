class MedianFinder:

    def __init__(self):
        # two heaps， large， small, minheap, maxheap
        # heaps should be equal size
        """
        A heap is a list that keeps one promise: heap[0] is always the smallest item. Think of it as a pile where you can only see and take the top.

        heapq.heappop(heap): remove and return the smallest

        Python only has a min-heap. To get a max-heap, store negatives: the smallest of -1, -5, -3 is -5, which is the largest original number. That is what every -1 * in this code is for.
        """
        # small holds the lower half as negatives (a max-heap)
        self.small, self.large = [], []

    def addNum(self, num: int) -> None:
        # Every new number goes into small first, negated. The next two blocks repair anything this breaks.
        heapq.heappush(self.small, -1 * num)

        # make sure every num small is <= every num in large
        if (self.small and self.large and (-1*self.small[0]) > self.large[0]):
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)

        # uneven size?
        if len(self.small) > len(self.large) + 1:
            val = -1 * heapq.heappop(self.small)
            heapq.heappush(self.large, val)
        if len(self.large) > len(self.small) + 1:
            val = heapq.heappop(self.large)
            heapq.heappush(self.small, -1 * val)

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return -1 * self.small[0]
        if len(self.large) > len(self.small):
            return self.large[0]
        
        return (-1 * self.small[0] + self.large[0]) / 2

















        
        