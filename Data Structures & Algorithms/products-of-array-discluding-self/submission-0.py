class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        if 0 in nums:
            out = [0 for _ in range(len(nums))]
            # zero_idx = nums.index(0)
            zero_idxs = [i for i, val in enumerate(nums) if val == 0]
            if len(zero_idxs) > 1:
                return out
            else:
                for zero_idx in zero_idxs:
                    prod = 1
                    for i in range(len(nums)):
                        if not i == zero_idx:
                            prod *= nums[i]
                    out[zero_idx] = prod
                return out
        else:
            prod = 1
            for i in range(len(nums)):
                prod *= nums[i]
            out = []
            for num in nums:
                out.append(prod//num)
            return out