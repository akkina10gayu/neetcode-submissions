class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        elif len(nums) == 1:
            return 1
        else:
            nums_sorted = sorted(nums)
            cons_lens = []
            for i in range(len(nums_sorted)):
                cons_len = 1
                # num = nums_sorted[i]
                cur_num = nums_sorted[i]
                for j in range(i+1,len(nums_sorted)):
                    if (cur_num+1) == nums_sorted[j]:
                        cons_len += 1
                        cur_num = nums_sorted[j]
                    elif cur_num == nums_sorted[j]:
                        continue
                    else:
                        cons_lens.append(cons_len)
                        break
                if j == len(nums_sorted)-1:
                    cons_lens.append(cons_len)
            return max(cons_lens)