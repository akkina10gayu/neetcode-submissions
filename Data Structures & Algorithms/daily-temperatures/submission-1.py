class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        out_days = [0] * len(temperatures)

        q = deque()

        for i in range(len(temperatures)-1, -1, -1):

            while q and temperatures[q[0]]<=temperatures[i]:
                q.popleft()
            if q:
                out_days[i] = q[0]-i
            q.appendleft(i)
        
        return out_days