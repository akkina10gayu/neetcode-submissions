class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        out = []
        window = {}
        for i in range(k):
            window[nums[i]] = window.get(nums[i], 0) + 1
        
        out.append(max(window.keys()))

        for r in range(k,len(nums)):
            window[nums[r]] = window.get(nums[r], 0) + 1
            l = r-k
            window[nums[l]] -= 1
            if not window[nums[l]]:
                del window[nums[l]]
            out.append(max(window.keys()))
        return out