class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return True
        from collections import deque
        q = deque(s[0])
        open_brackets = ["(", "{", "["]
        i = 1
        while i<len(s):
            if s[i] in open_brackets:
                q.append(s[i])
                i += 1
            else:
                if not q:
                    return False
                if s[i]==")" and q[-1]=="(":
                    q.pop()
                elif s[i]=="}" and q[-1]=="{":
                    q.pop()
                elif s[i]=="]" and q[-1]=="[":
                    q.pop()
                else:
                    return False
                i += 1
        if q:
            return False
        return True