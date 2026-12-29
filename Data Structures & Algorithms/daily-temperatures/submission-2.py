from collections import deque
class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0]*len(temperatures)
        q = deque()
        for i in range(len(temperatures)-1, -1, -1):
            while q and temperatures[q[-1]]<=temperatures[i]:
                q.pop()
            if q:
                result[i] = q[-1] - i
            q.append(i)
        return result