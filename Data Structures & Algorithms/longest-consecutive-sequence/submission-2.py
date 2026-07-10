class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        nums_set = set(nums)
        max_len = 0
        for x in nums_set:
            if x-1 not in nums_set:
                y = x+1
                while y in nums_set:
                    y += 1
                max_len = max(max_len, y-x)
        return max_len