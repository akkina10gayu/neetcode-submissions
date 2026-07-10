class Solution:
    def isPalindrome(self, s: str) -> bool:
        s_list = [char.lower() for char in s if char.isalnum()]
        s_rev = "".join(s_list[::-1])
        s_st = "".join(s_list)
        if s_st == s_rev:
            return True
        return False