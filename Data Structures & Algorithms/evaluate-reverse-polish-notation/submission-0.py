class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        operators = ["+", "-", "*", "/"]
        q = []
        pos = 0
        while pos<len(tokens):
            if tokens[pos] in operators:
                val_1 = q.pop()
                val_2 = q.pop()
                val = eval(f"{val_2}{tokens[pos]}{val_1}")
                q.append(int(val))
                
            else:
                q.append(int(tokens[pos]))
            pos += 1
        return q.pop()