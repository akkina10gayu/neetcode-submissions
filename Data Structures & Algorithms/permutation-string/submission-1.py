class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        k = len(s1)
        if k>len(s2):
            return False
        need, window = {}, {}
        for i in range(k):
            need[s1[i]] = need.get(s1[i], 0) + 1
            window[s2[i]] = window.get(s2[i], 0) + 1
        
        if need == window:
            return True
        
        for r in range(k,len(s2)):
            window[s2[r]] = window.get(s2[r], 0) + 1
            l = r-k
            window[s2[l]] -= 1
            if not window[s2[l]]:
                del window[s2[l]]
            if window == need:
                return True
        return False