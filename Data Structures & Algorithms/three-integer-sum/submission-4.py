class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        if not nums:
            return None
        result = []
        nums.sort()
        for i in range(len(nums)-2):
            if nums[i]>0: break
            if i==0 or (i>0 and nums[i]!=nums[i-1]):
                l = i+1
                r = len(nums)-1
                while l<r:
                    sum3 = nums[i]+nums[l]+nums[r]
                    if sum3 == 0:
                        result.append([nums[i], nums[l], nums[r]])
                    if sum3<=0:
                        while l+1<len(nums) and nums[l]==nums[l+1]:
                            l+=1
                        l+=1
                    else:
                        while r-1>-1 and nums[r]==nums[r-1]:
                            r-=1
                        r-=1
        return result