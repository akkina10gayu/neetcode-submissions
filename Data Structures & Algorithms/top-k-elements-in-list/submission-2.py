class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        out = []
        if not nums:
            return out
        elif k == 0:
            return out
        else:
            nums_dict = {}
            for val in nums:
                if val not in nums_dict:
                    nums_dict[val] = 0
                nums_dict[val] += 1
            freq_nums = {}
            for key,val in nums_dict.items():
                if val not in freq_nums:
                    freq_nums[val] = []             
                freq_nums[val] += [key]

            sorted_freq = sorted(freq_nums.keys(), reverse=True)
            for key in sorted_freq:
                if len(out)<k:
                    out += freq_nums[key]
                else:
                    return out
            
            return out