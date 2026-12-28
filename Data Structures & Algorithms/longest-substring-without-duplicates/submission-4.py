class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seq_len = 0
        check_set = set()
        l = 0
        for r in range(len(s)):
            while s[r] in check_set:
                check_set.remove(s[l])
                l += 1
            check_set.add(s[r])
            seq_len = max(seq_len, r-l+1)
        return seq_len