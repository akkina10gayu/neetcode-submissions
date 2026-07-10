class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq_dict = {}
        for num in nums:
            if num not in freq_dict:
                freq_dict[num] = 0
            freq_dict[num] += 1
        
        max_freq = max(freq_dict.values())
        freq_list = [[] for _ in range(max_freq+1)]
        for key, v in freq_dict.items():
            freq_list[v] += [key]
        
        out = []
        for i in range(max_freq, 0, -1):
            if len(out) < k:
                out += freq_list[i]
            if len(out) == k:
                return out
