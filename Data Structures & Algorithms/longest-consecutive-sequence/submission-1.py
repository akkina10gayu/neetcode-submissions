class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        elif len(nums) == 1:
            return 1
        else:
            nums = set(nums)
            max_len = 1
            for num in nums:
                if num-1 not in nums and num+1 in nums:
                    y = num+1
                    while y in nums:
                        y += 1
                    max_len = max(max_len, y-num)

            return max_len