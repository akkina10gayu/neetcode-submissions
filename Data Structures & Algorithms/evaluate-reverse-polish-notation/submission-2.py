from collections import deque
class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        q = deque()
        operators = ["+", "-", "*", "/"]
        for i in range(len(tokens)):
            if tokens[i] not in operators:
                q.append(int(tokens[i]))
            else:
                a = q.pop()
                b = q.pop()
                q.append(int(eval(f"{b} {tokens[i]} {a}")))
        return q.pop()