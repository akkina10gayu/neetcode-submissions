class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        long_len = 0
        c_freq = {}
        l = r = 0
        for r in range(len(s)):
            if s[r] not in c_freq:
                c_freq[s[r]] = 0
            c_freq[s[r]] += 1

            cell_count = r-l+1
            cur_k = cell_count - max(c_freq.values())
            if cur_k <= k:
                long_len = max(long_len, cell_count)
            else:
                c_freq[s[l]] -= 1
                if not c_freq[s[l]]:
                    c_freq.pop(s[l])
                l += 1

        return long_len