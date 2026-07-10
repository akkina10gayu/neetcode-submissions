class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        max_len = 1
        l = 0
        r = l
        visited = {}
        while r < len(s):
            if s[r] in visited:
                max_len = max(max_len, r-l)
                l = visited[s[r]]+1
                visited = {}
                r = l
            else:
                visited[s[r]] = r
                r += 1
                if r == len(s):
                    max_len = max(max_len, r-l)
        return max_len 
            

