class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        check_dict = {}
        l = 0
        max_len = 0
        for r in range(len(s)):
            if s[r] in check_dict:
                check_dict[s[r]] += 1
            else:
                check_dict[s[r]] = 1
            cur_k = sum(check_dict.values()) - max(check_dict.values())
            if cur_k <= k:
                max_len = max(max_len, r-l+1)
            else:
                check_dict[s[l]] -= 1
                if not check_dict[s[l]]:
                    del check_dict[s[l]]
                l += 1
        return max_len