import heapq
class MedianFinder:

    def __init__(self):
        self.min_heap = [] #second half of nums
        self.max_heap = [] #first half of nums
        heapq.heapify(self.min_heap)
        heapq.heapify(self.max_heap)
        

    def addNum(self, num: int) -> None:
        if len(self.min_heap) <= len(self.max_heap):
            if not self.min_heap:
                heapq.heappush(self.min_heap, num)
            else:
                num1 = -1*self.max_heap[0]
                if num >= num1:
                    heapq.heappush(self.min_heap, num)
                else:
                    heapq.heappop(self.max_heap)
                    heapq.heappush(self.min_heap, num1)
                    heapq.heappush(self.max_heap, -1*num)
        else:
            num2 = self.min_heap[0]
            if num <= num2:
                heapq.heappush(self.max_heap, -1*num)
            else:
                heapq.heappop(self.min_heap)
                heapq.heappush(self.min_heap, num)
                heapq.heappush(self.max_heap, -1*num2)
                    
        

    def findMedian(self) -> float:
        if len(self.min_heap) == len(self.max_heap) == 0:
            return None
        if len(self.min_heap) == len(self.max_heap):
            return (self.min_heap[0]+(-1*self.max_heap[0]))/2
        else:
            return self.min_heap[0]
        
        
        