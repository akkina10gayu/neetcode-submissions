class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count_dict = {}
        counted = []
        for num in nums:
            count = 0
            if num not in counted:
                counted.append(num)
                for i in range(len(nums)):
                    if num == nums[i]:
                        count += 1
                if count in count_dict:
                    num_list = count_dict[count]
                    count_dict[count] = num_list + [num]
                else:
                    count_dict[count] = [num]
        out = []
        keys_sorted = sorted(list(count_dict.keys()), reverse=True)
        for key in keys_sorted:
            if len(out) < k:
                out += count_dict[key]
            else:
                return out
        
        return out