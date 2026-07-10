class Solution:
    def search(self, nums: List[int], target: int) -> int:
        if not nums:
            return -1
        if len(nums)==1:
            return 0 if nums[0]==target else -1
        l = 0
        r = len(nums)-1
        while l<=r:
            mid = (l+r)//2
            if nums[mid]==target:
                return mid
            if nums[l]<=nums[mid] and nums[mid]<=nums[r]:
                if target < nums[mid]:
                    r = mid-1
                else:
                    l = mid+1
            elif nums[l]>=nums[mid] and nums[mid]>=nums[r]:
                if target < nums[mid]:
                    l = mid+1
                else:
                    r = mid-1
            elif nums[l]>=nums[mid] and nums[mid]<=nums[r]:
                if target >= nums[l] or target<nums[mid]:
                    r = mid-1
                else:
                    l = mid+1
            elif nums[l]<=nums[mid] and nums[mid]>=nums[r]:
                if target > nums[mid] or target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
        return -1
