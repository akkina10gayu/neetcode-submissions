class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        if not stones:
            return None
        import heapq
        neg_stones = [-num for num in stones]
        heapq.heapify(neg_stones)
        while len(neg_stones)>1:
            frst = heapq.heappop(neg_stones)
            sec = heapq.heappop(neg_stones)
            heapq.heappush(neg_stones, -(-frst+sec))
        return -neg_stones[0]