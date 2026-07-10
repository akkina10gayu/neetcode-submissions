class Solution:
    def isValid(self, s: str) -> bool:
        from collections import deque
        q = deque()

        inp_per = ["(","[","{"]
        out_per = [")","]","}"]

        if len(s)%2 != 0:
            return False

        if s[0] in inp_per:
            q.append(s[0])
        else:
            return False
        pos = 1
        while pos<len(s):
            if s[pos] in out_per:
                if q:
                    inp = q.pop()
                    out = s[pos]
                    if inp == "(" and out == ")":
                        pos += 1
                    elif inp == "[" and out == "]":
                        pos += 1
                    elif inp == "{" and out == "}":
                        pos += 1
                    else:
                        return False
                else:
                    return False
            elif s[pos] in inp_per:
                q.append(s[pos])
                pos += 1
        if q:
            return False
        return True