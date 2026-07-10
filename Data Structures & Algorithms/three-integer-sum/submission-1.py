class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return []
        if len(nums) < 3:
            return []
        out = set()
        nums_sorted = sorted(nums)
        for i in range(len(nums_sorted)-2):
            if i>0 and nums_sorted[i] == nums_sorted[i-1]:
                continue
            l, r = i+1, len(nums_sorted)-1
            while l<r:
                sum_val = nums_sorted[i] + nums_sorted[l] + nums_sorted[r]
                if sum_val < 0:
                    l += 1
                elif sum_val > 0:
                    r -= 1
                else:
                    out.add(tuple(sorted((nums_sorted[i],nums_sorted[l],nums_sorted[r]))))
                    l += 1

        out_list = []
        for val in out:
            out_list.append(list(val))
        return out_list