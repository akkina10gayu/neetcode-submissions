class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        if not nums:
            return []
        nums.sort()
        result = []
        current_combination = []

        def backtracking(index, s):
            if s == 0:
                result.append(current_combination[:]) # appends the copy of current combination
            if s < nums[index]:
                return
            for i in range(index, len(nums)):
                current_combination.append(nums[i])
                backtracking(i, s-nums[i])
                current_combination.pop()
        backtracking(0,target)
        return result