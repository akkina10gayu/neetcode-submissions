class Solution:
    def findMin(self, nums: List[int]) -> int:
        if not nums:
            return None
        left = 0
        right = len(nums)-1
        while left<=right:
            
            if left==right:
                return nums[left]
            mid = (left+right)//2
            if nums[left]>nums[mid] and nums[mid]<nums[right]: #decreasing at left of mid
                right = mid
            elif nums[left]<nums[mid] and nums[mid]>nums[right]: #decreasing at the right of mid
                left = mid+1
            elif nums[left]<=nums[mid] and nums[mid]<=nums[right]: #increasing (sorted in ascending order)
                return nums[left]
            elif nums[left]>=nums[mid] and nums[mid]>=nums[right]: #decreasing (sorted in descending order)
                return nums[right]