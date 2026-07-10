class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_c = list(s)
        t_c = list(t)

        s_sorted = ''.join(sorted(s_c))
        t_sorted = ''.join(sorted(t_c))

        if s_sorted == t_sorted:
            return True
        else:
            return False
        