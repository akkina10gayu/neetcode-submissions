class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        stack = []
        for pos, sp in sorted(zip(position, speed), reverse = True):
            rem_dis = target - pos
            if not stack:
                stack.append(rem_dis/sp) # adding the time
            elif rem_dis/sp > stack[-1]:
                stack.append(rem_dis/sp) # add the time if nex car takes more time
        return len(stack)
            