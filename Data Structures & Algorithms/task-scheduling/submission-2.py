import heapq
from collections import deque
class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        task_dict = {}
        for task in tasks:
            task_dict[task] = task_dict.get(task, 0) + 1
        max_heap = []
        heapq.heapify(max_heap)
        for task in task_dict:
            heapq.heappush(max_heap, -1*task_dict[task])
        q = deque()
        interval = 0
        while len(max_heap)>0 or q:
            interval += 1
            if max_heap:
                l = -1*heapq.heappop(max_heap)
                l -= 1
                if l > 0:
                    wait_tm = interval + n
                    q.append((l, wait_tm))
            if q and q[0][1] == interval:
                freq, _ = q.popleft()
                heapq.heappush(max_heap, -1*freq)
        return interval