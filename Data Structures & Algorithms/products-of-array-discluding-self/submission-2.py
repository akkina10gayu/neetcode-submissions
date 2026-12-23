class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        out = [0]*len(nums)
        zero_index = []
        total_product = 1
        
        for i in range(len(nums)):
            if nums[i] == 0:
                zero_index += [i]
            else:
                total_product *= nums[i]
        if len(zero_index) > 1:
            return out
            
        if len(zero_index)==1:
            out[zero_index[0]] = total_product
            return out
        
        for i in range(len(nums)):
            out[i] = total_product//nums[i]
        return out        