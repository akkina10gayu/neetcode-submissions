class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        check_set = set()
        long_len = 0
        for i in range(len(s)):
            j = i
            while j < len(s):
                if s[j] not in check_set:
                    check_set.add(s[j])
                    j += 1
                else:
                    long_len = max(long_len, len(check_set))
                    check_set = set()
                    break
            if check_set:
                long_len = max(long_len, len(check_set))
                check_set = set()
        return long_len
