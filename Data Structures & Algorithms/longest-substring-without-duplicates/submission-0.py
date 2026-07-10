class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0 or len(s) == 1:
            return len(s)

        # visited = []
        # left = right = 0
        # max_str_len = 0
        # while right<len(s):
        #     if s[right] not in visited:
        #         visited.append(s[right])
        #         # if (right-left+1) > max_str_len:
        #         #     max_str_len = right-left
        #         right += 1
        #         if right == len(s) :
        #             if (right-left) > max_str_len:
        #                 max_str_len = right-left
                        
        #     else:
        #         if (right-left) > max_str_len:
        #             max_str_len = right-left
        #         left = right
        #         visited = []
            
        # return max_str_len

        
        max_str_len = 0
        
        for left in range(len(s)):
            visited = []
            updated = False
            for right in range(left,len(s)):
                if s[right] in visited:
                    if (right-left) > max_str_len:
                        max_str_len = right-left
                    updated = True
                    break
                else:
                    visited.append(s[right])
            
            if right==len(s)-1 and not updated:
                if (right-left+1) > max_str_len:
                    max_str_len = right-left+1

        return max_str_len