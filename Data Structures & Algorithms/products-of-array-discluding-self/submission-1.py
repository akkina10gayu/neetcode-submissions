class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod, zero_ind = 1, []
        for i in range(len(nums)):
            if nums[i] != 0:
                prod *= nums[i]
            else:
                zero_ind += [i]
        
        if len(zero_ind) > 1:
            return [0]*len(nums)
        elif len(zero_ind) == 1:
            out = [0]*len(nums)
            out[zero_ind[0]] = prod
            return out
        else:
            out = [0]*len(nums)
            for i in range(len(nums)):
                out[i] = prod//nums[i]
            return out