import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        min_heap = []
        # heapq.heapify(min_heap)
        for i in range(len(points)):
            x, y = points[i][0], points[i][1]
            dist = (x**2 + y**2)**0.5
            min_heap.append((dist, (x,y)))
        heapq.heapify(min_heap)
        result = []
        for _ in range(k):
            _, coor = heapq.heappop(min_heap)
            result.append([coor[0], coor[1]])
        return result