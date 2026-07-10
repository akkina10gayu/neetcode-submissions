class Solution:
    def isPalindrome(self, s: str) -> bool:
        import re

        clean_s = re.sub(r'[^a-zA-Z0-9]', '', s).lower()
        reversed_s = ''.join(list(clean_s)[::-1])
        if clean_s == reversed_s:
            return True
        else:
            return False