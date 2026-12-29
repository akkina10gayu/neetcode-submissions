class Solution:
    def isValid(self, s: str) -> bool:
        if not s:
            return True
        from collections import deque
        q = deque()

        open_brackets = ["(", "{", "["]
        for i in range(len(s)):
            if s[i] in open_brackets:
                q.append(s[i])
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
        if q:
            return False
        return True