from collections import deque
class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        q = deque()
        for pos, sp in sorted(zip(position, speed), reverse = True):
            dis = target - pos
            tm = dis/sp
            if not q:
                q.append((pos, tm))
            else:
                if tm > q[-1][1] and q[-1][0] != pos:
                    q.append((pos, tm))
        return len(q)