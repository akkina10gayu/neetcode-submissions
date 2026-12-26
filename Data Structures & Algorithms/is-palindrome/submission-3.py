class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_new = "".join(ch.lower() for ch in s if ch.isalnum())
        l, r = 0, len(s_new)-1
        while l<r:
            if s_new[l] != s_new[r]:
                return False
            l += 1
            r -= 1
        return True 