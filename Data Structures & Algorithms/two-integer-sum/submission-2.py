class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        rem_dict = {}
        for i in range(len(nums)):
            rem = target - nums[i]
            if rem in rem_dict:
                return [rem_dict[rem], i]
            else:
                rem_dict[nums[i]] = i
