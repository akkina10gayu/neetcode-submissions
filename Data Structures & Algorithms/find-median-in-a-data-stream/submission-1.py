import heapq
class MedianFinder:

    def __init__(self):
        self.min_heap = []
        self.max_heap = []
        heapq.heapify(self.min_heap)
        heapq.heapify(self.max_heap)

    def addNum(self, num: int) -> None:
        if len(self.min_heap) == len(self.max_heap):
            if not self.min_heap:
                heapq.heappush(self.min_heap, num)
            else:
                l = -1*self.max_heap[0]
                if num < l:
                    heapq.heappop(self.max_heap)
                    heapq.heappush(self.max_heap, -1*num)
                    heapq.heappush(self.min_heap, l)
                else:
                    heapq.heappush(self.min_heap, num)
        else:
            r = self.min_heap[0]
            if num > r:
                heapq.heappop(self.min_heap)
                heapq.heappush(self.min_heap, num)
                heapq.heappush(self.max_heap, -1*r)
            else:
                heapq.heappush(self.max_heap, -1*num)


    def findMedian(self) -> float:
        if len(self.min_heap) > len(self.max_heap):
            return self.min_heap[0]
        else:
            return (self.min_heap[0] + -1*self.max_heap[0])/2
        
        