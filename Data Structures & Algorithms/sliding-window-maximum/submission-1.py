class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        out = []
        window = {}
        for i in range(k):
            window[nums[i]] = window.get(nums[i], 0) + 1
        
        out += [max(window.keys())]
        l = 0

        for r in range(k,len(nums)):
            window[nums[r]] = window.get(nums[r], 0) + 1
            window[nums[l]] -= 1
            if not window[nums[l]]:
                del window[nums[l]]
            l += 1
            out += [max(window.keys())]

        return out