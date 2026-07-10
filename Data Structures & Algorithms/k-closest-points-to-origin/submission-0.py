class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = []
        for point in points:
            x,y = point
            dist = x**2+y**2
            if len(max_heap) < k:
                max_heap.append((-dist, point))
                if len(max_heap) == k:
                    heapq.heapify(max_heap)
                continue       
            if -dist > max_heap[0][0]:
                heapq.heappop(max_heap)
                heapq.heappush(max_heap, (-dist, point))
        
        close_points = [point[1] for point in max_heap]
        return close_points