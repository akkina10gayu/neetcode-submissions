class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        if len(numbers)==2 and numbers[0]+numbers[1]==target:
            return [1,2]
        l = 0
        r = len(numbers)-1
        while l < r:
            num_sum = numbers[l]+numbers[r]
            if num_sum == target:
                return [l+1, r+1]
            elif num_sum < target:
                l += 1
            else:
                r -= 1
            