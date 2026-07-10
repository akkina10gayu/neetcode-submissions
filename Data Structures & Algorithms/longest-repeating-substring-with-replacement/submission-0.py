class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        if k == 0:
            long_len = 0
            for i in range(len(s)-1):
                cur_len = 1
                cur_char = s[i]
                j=i+1
                while j < len(s):
                    if s[j]==s[j-1]:
                        cur_len += 1
                        j+=1
                    else:
                        break
                long_len = max(long_len, cur_len)

        else:
            long_len = 0
            left = 0
            right = 1
            cur_k = k
            cur_len = 1
            visited = set()
            # cur_char = s[left]
            # visited.add(s[left])
            while right < len(s) :
                if s[right] == s[left]:
                    cur_len += 1
                else:
                    if cur_k > 0:
                        if cur_k == k:
                            next_left = right

                        cur_len += 1
                        cur_k -= 1
                    else:
                        long_len = max(long_len, cur_len)
                        visited.add(s[left])
                        left = next_left
                        # if len(s[left:])>long_len:
                        right = left
                        cur_len = 1
                        cur_k = k
                        # else:
                        #     break
                right += 1
            # if right == len(s) and cur_k == 0:
            if cur_k>0 and s[left] not in visited:
                right = left -1 
                while right>=0:
                    if s[right]==s[left]:
                        cur_len += 1
                    else:
                        if cur_k>0:
                            cur_len += 1
                            cur_k -= 1
                    right -= 1


            long_len = max(long_len, cur_len)
        return long_len